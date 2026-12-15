"""Cliente Bedrock Converse para el loop mínimo del agente.

Decisión del 10 de diciembre de 2026: Bedrock directo para el fin de
semana 1. No hay modelo por defecto ni credenciales en este archivo:
el modelo se elige con BEDROCK_MODEL_ID (el ID del modelo Claude
habilitado en la consola de Bedrock) y la región con AWS_REGION.
Las credenciales de AWS llegan por el entorno / AWS CLI, nunca aquí.

Si BEDROCK_MODEL_ID no está definido, main.py usa el stub local y
no se gasta nada.
"""
import json
import os
from pathlib import Path

MAX_TOOL_TURNS = 3

_ENV_LOADED = False


def load_dotenv(path=None):
    """Carga KEY=VALUE desde el .env de la raíz del proyecto, si existe.

    Sin dependencias (nada de python-dotenv para el fin de semana 1).
    No pisa variables ya definidas en el entorno: lo que exportes en
    tu sesión manda sobre el archivo. Ignora comentarios y líneas
    vacías, acepta el prefijo `export ` y comillas simples o dobles.
    """
    global _ENV_LOADED
    if _ENV_LOADED:
        return
    _ENV_LOADED = True
    env_path = Path(path) if path else Path(__file__).resolve().parent.parent / ".env"
    try:
        lines = env_path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return  # Sin .env: modo stub, como hasta ahora.
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        if line.startswith("export "):
            line = line[len("export "):].strip()
        key, _, value = line.partition("=")
        key, value = key.strip(), value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        if key and key not in os.environ:
            os.environ[key] = value

TOOL_SPEC = {
    "toolSpec": {
        "name": "buscar_correos",
        "description": "Busca correos por texto. Solo lectura; devuelve metadatos.",
        "inputSchema": {
            "json": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Texto a buscar en los correos."},
                    "max_results": {"type": "integer", "description": "Máximo de resultados (por defecto 3)."},
                },
                "required": ["query"],
            }
        },
    }
}


def bedrock_config():
    """Devuelve (model_id, region) o (None, region) si no hay modelo.

    Lee primero el .env de la raíz del proyecto (sin pisar el entorno),
    así basta copiar .env.example a .env y rellenarlo, como dice el
    checklist del fin de semana 1.
    """
    load_dotenv()
    return os.environ.get("BEDROCK_MODEL_ID") or None, os.environ.get("AWS_REGION") or os.environ.get("AWS_DEFAULT_REGION") or "us-east-1"


def _client(region):
    import boto3  # Import perezoso: el modo stub corre sin boto3 instalado.

    return boto3.client("bedrock-runtime", region_name=region)


def _as_tool_payload(value):
    """Bedrock exige un objeto JSON como resultado de herramienta."""
    if isinstance(value, dict):
        return value
    return {"resultado": value}


def chat(system_prompt, user_text, history, tools, tool_specs=None):
    """Un turno con Bedrock Converse, con loop de herramientas.

    history es la lista de mensajes Converse ya intercambiados.
    tool_specs permite usar los esquemas del servidor MCP; si es None se
    usa la especificación local de `buscar_correos`.
    Devuelve (respuesta_texto, history_actualizado).
    """
    model_id, region = bedrock_config()
    if not model_id:
        raise RuntimeError("Falta BEDROCK_MODEL_ID. Define el ID del modelo Claude habilitado en Bedrock.")

    client = _client(region)
    messages = list(history) + [{"role": "user", "content": [{"text": user_text}]}]
    tool_config = {"tools": tool_specs or [TOOL_SPEC]}
    system = [{"text": system_prompt}]
    reply_parts = []

    for _ in range(MAX_TOOL_TURNS + 1):
        response = client.converse(
            modelId=model_id,
            system=system,
            messages=messages,
            toolConfig=tool_config,
        )
        message = response["output"]["message"]
        messages.append(message)

        tool_uses = [c["toolUse"] for c in message.get("content", []) if "toolUse" in c]
        reply_parts.extend(c["text"] for c in message.get("content", []) if "text" in c)

        if not tool_uses:
            break

        tool_results = []
        for use in tool_uses:
            name = use["name"]
            args = use.get("input", {}) or {}
            if name not in tools:
                result = {"error": f"Herramienta no documentada: {name}"}
            else:
                try:
                    result = tools[name](**args)
                except Exception as exc:  # noqa: BLE001 - el modelo recibe el error
                    result = {"error": f"{type(exc).__name__}: {exc}"}
            result = _as_tool_payload(result)
            tool_results.append(
                {"toolResult": {"toolUseId": use["toolUseId"], "content": [{"json": result}]}}
            )
        messages.append({"role": "user", "content": tool_results})
    else:
        reply_parts.append("\n[Se alcanzó el límite de llamadas a herramientas en este turno.]")

    return "".join(reply_parts) or "[Bedrock devolvió una respuesta vacía.]", messages


def describe_config():
    model_id, region = bedrock_config()
    return f"Bedrock (modelo: {model_id or 'sin definir'}, región: {region})"


if __name__ == "__main__":
    print(describe_config())
    print(json.dumps(TOOL_SPEC, ensure_ascii=False, indent=2))
