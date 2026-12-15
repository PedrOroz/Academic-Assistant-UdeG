"""Loop mínimo del agente: chat -> modelo -> herramienta -> respuesta.

Fin de semana 1, decisión del 10 de diciembre de 2026: Bedrock
directo (Converse). Si BEDROCK_MODEL_ID no está definido, corre en
modo stub sin gastar nada y sin llamar a AWS. La voz (Polly /
Transcribe) queda para después del MVP: ver tools/voice.py.
No hay credenciales en este archivo.
"""
import sys
from pathlib import Path

# Permite correrlo desde la raíz del proyecto: python src/main.py
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from bedrock_client import bedrock_config, chat as bedrock_chat, describe_config
from mcp_client import MCPToolClient
from persona import build_system_prompt, load_persona
from tools.gmail_read import buscar_correos

ROOT = Path(__file__).resolve().parent.parent
TOOLS = {"buscar_correos": buscar_correos}


def build_tooling():
    """Conecta el servidor MCP de Gmail; si falla, usa el stub local.

    Devuelve (tools, tool_specs, etiqueta, cliente_o_None). El chat sigue
    funcionando sin Gmail: el modelo recibe el error como resultado de la
    herramienta y puede explicarlo, sin romper el loop.
    """
    try:
        client = MCPToolClient(
            sys.executable,
            ["-m", "tools.gmail_mcp_server"],
            cwd=ROOT,
            name="gmail",
        ).start()
    except Exception as exc:  # noqa: BLE001 - degradar a stub es lo esperado
        print(f"[Aviso] Gmail MCP no disponible ({exc}). Uso el stub local.", file=sys.stderr)
        return TOOLS, None, "stub local de Gmail (sin acceso real)", None
    return client.as_tools(), client.specs(), "Gmail MCP (solo lectura)", client


def run_stub_model(system_prompt: str, user_text: str) -> str:
    """Placeholder sin AWS: muestra qué herramienta se llamaría."""
    if "correo" in user_text.lower() or "gmail" in user_text.lower():
        result = TOOLS["buscar_correos"](query=user_text, max_results=3)
        return f"[stub] Llamé a buscar_correos y obtuve: {result}"
    return "[stub] Sin herramienta. System prompt usado (primeros 200 caracteres): " + system_prompt[:200]


def main() -> None:
    persona = load_persona("persona.json")
    system_prompt = build_system_prompt(persona)
    model_id, _region = bedrock_config()
    mode = describe_config() if model_id else "stub local (sin BEDROCK_MODEL_ID; no se llama a AWS)"
    tools, tool_specs, tools_label, mcp = build_tooling()
    print(f"Agente listo. Personalidad: {persona.get('nombre')} ({persona.get('tono')})")
    print(f"Modo: {mode}")
    print(f"Herramientas: {tools_label}")
    print("Escribe 'salir' para terminar.")
    history = []
    try:
        while True:
            user_text = input("Tú: ").strip()
            if user_text.lower() in {"salir", "exit", "quit"}:
                break
            if model_id:
                try:
                    reply, history = bedrock_chat(
                        system_prompt, user_text, history, tools, tool_specs
                    )
                except Exception as exc:  # noqa: BLE001 - mostrar el error y seguir en stub
                    print(f"[Bedrock falló: {exc}. Sigo en modo stub para este turno.]")
                    reply = run_stub_model(system_prompt, user_text)
            else:
                reply = run_stub_model(system_prompt, user_text)
            print(f"{persona.get('nombre', 'Asistente')}:", reply)
    except (KeyboardInterrupt, EOFError):
        print()
    finally:
        if mcp is not None and not mcp.stop():
            print("[Aviso] El servidor MCP no cerró a tiempo.", file=sys.stderr)


if __name__ == "__main__":
    main()
