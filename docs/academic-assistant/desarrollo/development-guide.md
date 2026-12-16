# Guía de desarrollo

## Requisitos

- Python en una versión fijada por el equipo. El README recomienda Python 3.12+ por PySide6 y señala desarrollo actual con Python 3.14; validar compatibilidad real antes de empaquetar Windows.
- Git y `pip`.
- Para pruebas offline: dependencias de `requirements.txt`; no hacen falta credenciales Google ni AWS.
- Para Bedrock/Google: usar credenciales locales con mínimo privilegio y aprobación; nunca pegarlas en código, logs o commits.

## Preparar entorno

PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install PySide6
```

La app offline solo necesita PySide6. `python -m pip install -r requirements.txt` instala dependencias adicionales para desarrollar el CLI y herramientas Google. Para el piloto desktop no hace falta `.env`; no configures AWS ni Google.

`.env` debe permanecer local si se trabaja en el CLI. `BEDROCK_MODEL_ID` vacío mantiene el modo stub y evita llamadas a AWS. Solo si se ha aprobado una prueba real, configurar modelo/región autorizados y credenciales AWS por la cadena de credenciales local (no guardar claves en `.env`).

## Ejecutar y probar el piloto técnico

Desde la raíz:

```powershell
python src\desktop_app.py
```

La app local usa solo documentos Markdown de `docs/mock_oficial/`; no inicia OAuth, Bedrock ni MCP. Ejecutar sus pruebas (la UI configura Qt offscreen):

```powershell
python -m unittest discover -s tests -p test_demo_knowledge.py -v
python -m unittest discover -s tests -p test_desktop_app.py -v
```

El loop CLI separado puede iniciar Bedrock/MCP según su configuración; no forma parte del piloto de feedback y requiere autorización para cualquier conexión real:

```powershell
python src\main.py
python -m unittest discover -s tests -v
```

El test MCP usa servidor falso y está diseñado para funcionar offline. No usar una cuenta estudiantil real para pruebas no aprobadas. `python -m tools.gmail_auth` inicia OAuth si se configura `.secrets/credentials.json`; no ejecutar sin autorización, y no versionar ni compartir `.secrets/`.

## Estructura existente

- `src/main.py`: loop CLI, stub y orquestación.
- `src/bedrock_client.py`: configuración y cliente Bedrock Converse.
- `src/mcp_client.py`: puente a servidores MCP stdio.
- `src/desktop_app.py`: interfaz PySide6 offline, fuentes mock y organizador sintético.
- `src/demo_knowledge.py`: extracción por sección, coincidencia léxica y citas de los documentos mock.
- `tools/gmail_auth.py`: OAuth de escritorio y revisión de scopes.
- `tools/gmail_mcp_server.py`: operaciones Google de lectura permitidas; Drive solo metadatos.
- `tools/gmail_read.py`: herramienta stub.
- `tests/`: pruebas offline de MCP, retrieval demo, política de acceso Google y UI PySide6.

FastAPI, persistencia, RAG vectorial y despliegue no están implementados. La búsqueda léxica local del prototipo no utiliza ChromaDB ni sentence-transformers.

## Convenciones para cambios futuros

- Mantener funciones de aplicación independientes de proveedor y UI.
- Definir contratos tipados y resultados estructurados con citas y errores.
- Añadir tests offline primero; mockear modelo/proveedores; probar autorización y tenant en negativo.
- No agregar escrituras a herramientas sin decisión aprobada, controles y caso de prueba.
- No imprimir cuerpos, prompts, tokens ni credenciales.
- Actualizar ADR cuando cambie una decisión, no solo el stack declarativo.

## Diagnóstico básico

- **Stub inesperado:** comprobar que `BEDROCK_MODEL_ID` esté definido localmente y que `src/bedrock_client.py` cargue `.env`; el modo stub es comportamiento intencional si falta modelo.
- **MCP falla:** el loop actual puede degradar a `gmail_read.py` stub; comprobar advertencia, instalación MCP y servidor, sin asumir que hay acceso real.
- **OAuth no válido:** la app del piloto no usa OAuth. En el entorno separado de Google, revisar scopes y expiración con `python -m tools.gmail_auth --check` solo con autorización.
- **Drive:** el código actual solicita `drive.metadata.readonly`, devuelve metadatos y no expone herramientas de escritura. Los tokens antiguos que incluyen `drive.file` se rechazan; volver a autorizar con `python -m tools.gmail_auth`.

Véase [stack](tech-stack.md), [seguridad](../seguridad/security-policy.md) y [arquitectura](../arquitectura/system-architecture.md).
