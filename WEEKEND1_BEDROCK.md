# Fin de semana 1 — Pre-flight Bedrock directo

**Fecha:** jueves 10 de diciembre de 2026 (tarde). Fin de semana 1: sábado 12 – domingo 13 de diciembre de 2026.
**Decisión registrada:** Bedrock directo para el fin de semana 1; voz (Polly / Transcribe) solo después del MVP.
**Estado real del esqueleto (verificado 12 dic 2026):** `src/main.py` y `src/bedrock_client.py` compilan, el modo stub corre sin llamar a AWS y la llamada real a Bedrock funciona con `us.anthropic.claude-haiku-4-5-20251001-v1:0` en `us-east-1` (Claude Haiku 5.5 aparece en la cuenta pero `Converse` devuelve `AccessDenied`). El servidor MCP propio de Gmail (solo lectura) está implementado y probado offline; falta el OAuth de Google para la prueba con correo real.

## Antes de sentarte a programar (15–20 min, sin gastar créditos)

1. **Acceso al modelo en la consola de Bedrock** — Model access → pide acceso al modelo Claude que vas a usar. Sin esto, la llamada falla aunque todo lo demás esté bien. Anota el `BEDROCK_MODEL_ID` exacto que te muestra la consola; no hay modelo por defecto en el código.
2. **Región** — `.env.example` trae `AWS_REGION=us-east-1`. Confirma que el modelo está habilitado en esa región; si no, cambia la región en `.env` al lugar donde sí lo esté.
3. **Credenciales por AWS CLI, no en el repo** — `aws configure` en tu máquina. Nunca pongas llaves en `.env` ni en el código.
4. **Alarma de presupuesto desde el día 1** — AWS Budgets, alarma a 50 USD y otra a 100 USD sobre tus 150 USD en créditos, como dice `PLAN.md` §5.
5. **Entorno mínimo** — para el fin de semana 1 bastan `boto3` y las librerías del MCP de Gmail. No instales todavía ChromaDB, sentence-transformers ni Presidio: son de la semana 2 y alargan la instalación.
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # en Windows: .venv\Scripts\activate
   pip install boto3 mcp google-api-python-client google-auth-oauthlib google-auth-httplib2
   cp .env.example .env        # y rellena BEDROCK_MODEL_ID y AWS_REGION
   ```
   El repo ya trae `.gitignore` con `.env` y `.venv/` (añadido el 11 de diciembre de 2026), así que el primer `git add` no sube tu `.env`. El código lee ese `.env` al arrancar (`load_dotenv` en `src/bedrock_client.py`, sin dependencias); si exportas las variables en tu sesión, esas mandan sobre el archivo.

## Prueba de humo (1 minuto, costo de unos centavos como mucho)

```bash
python src/main.py
# Escribe: hola
# Escribe: salir
```

- **Qué esperar si Bedrock funciona:** `Modo: Bedrock (modelo: <tu id>, región: <tu región>)` y una respuesta real de Claude, no `[stub]`.
- **Qué esperar si algo falla:** el programa imprime `[Bedrock falló: ... Sigo en modo stub para este turno.]` y sigue en stub. Ese mensaje de error es el diagnóstico: léelo antes de tocar código.
- **Qué NO esperar todavía:** que busque correos de verdad. El servidor MCP de Gmail (`tools/gmail_mcp_server.py`) ya existe y el agente lo arranca, pero sin el token de OAuth las herramientas devuelven un error explicando qué comando correr. Conectar Gmail real es el último paso del fin de semana 1.

## Gmail MCP (solo lectura) — implementado, falta autorizar

- Servidor: `tools/gmail_mcp_server.py` (stdio, scope `gmail.readonly`, solo peticiones GET; `buscar_correos` y `leer_correo`).
- Puente: `src/mcp_client.py`; si el servidor no arranca, `main.py` usa `tools/gmail_read.py` como stub.
- Login (una vez): crea un proyecto en Google Cloud, habilita la Gmail API, configura la pantalla de consentimiento y un cliente OAuth **Desktop app**; guarda el JSON como `.secrets/credentials.json` y corre:
  ```bash
  python -m tools.gmail_auth          # abre el navegador y guarda .secrets/token.json (chmod 600)
  python -m tools.gmail_auth --check  # valida el token y muestra la cuenta
  ```
- `.secrets/` está en `.gitignore`; el token nunca entra al repo ni al `.env`.
- Prueba offline del puente (sin Gmail): `python -m unittest tests.test_mcp_bridge -v`.

## Si la llamada a Bedrock falla, revisa en este orden

1. ¿El modelo tiene acceso concedido en Model access? (el error más común)
2. ¿El `BEDROCK_MODEL_ID` es exactamente el de la consola, y la región coincide?
3. ¿Las credenciales de AWS CLI son las de la cuenta con los créditos?
4. ¿`boto3` está instalado dentro del venv activo? (`pip show boto3`)

## Fuera de alcance este fin de semana

- Voz (Polly / Transcribe): después del MVP, como decidiste. `tools/voice.py` rechaza su uso a propósito.
- RAG / Drive: semana 2, con apuntes no sensibles (MongoDB o Python) primero.
- No se creó ningún recurso en AWS ni se gastó nada de los créditos al preparar esto.
