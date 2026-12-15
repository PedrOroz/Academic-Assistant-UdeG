# Tech Spec — Interfaz de escritorio (Juancho UDG)

## 1. Tecnologías detectadas (estado real)

| Área | Tecnología | Evidencia en repo | Estado |
|---|---|---|---|
| Lenguaje | Python 3.14 (`.venv`) | `.venv/`, ejecución local | Implementado |
| IA | AWS Bedrock Runtime (Converse) | `src/bedrock_client.py` (`boto3`, `converse`) | Implementado |
| Modelo configurado | `us.anthropic.claude-haiku-4-5-20251001-v1:0` | `.env` | Configurado |
| Integración herramientas | MCP (stdio) | `src/mcp_client.py`, `tools/gmail_mcp_server.py` | Implementado |
| Google APIs | Gmail/Drive/Classroom | `tools/gmail_mcp_server.py`, `tools/gmail_auth.py` | Implementado |
| Auth Google | OAuth desktop (navegador externo) | `tools/gmail_auth.py` (`InstalledAppFlow.run_local_server`) | Implementado |
| Pruebas | unittest | `tests/test_mcp_bridge.py` | Implementado (4 tests OK) |
| Dependencias futuras | PyMuPDF, python-docx, chromadb, sentence-transformers, presidio, streamlit | `requirements.txt` | No instaladas / no usadas |
| GUI escritorio | — | no hay framework GUI en código | No implementado |

## 2. Decisiones técnicas (confirmadas)

- **Framework de escritorio:** PySide6 (Qt for Python, LGPL).
- **SO objetivo:** Windows 10/11 (x64).
- **Persistencia de chat:** solo memoria de sesión (sin SQLite/JSON para historial).
- **Tema:** seleccionable (Claro / Oscuro / Sistema).
- **Distribución:** empaquetado Windows (PyInstaller).
- **OAuth:** navegador externo (flujo actual), no embebido.

## 3. Framework de escritorio

### 3.1 Selección: PySide6
**Justificación:**
- Widgets nativos/maduros para escritorio (QMainWindow, QStackedWidget, QThread, QSS).
- Buen soporte para layouts complejos (sidebar + chat + paneles).
- Licencia LGPL compatible con empaquetado.
- Permite tema claro/oscuro por QSS y detección de tema del sistema.

**Alternativas descartadas (para este caso):**
- Tkinter/CustomTkinter: más rápido para prototipo, pero menor flexibilidad para UI moderna compleja.
- Streamlit (presente en requirements): orientado a web/local server; no cumple requisito de app de escritorio nativa.
- Electron/Tauri: introduciría stack web adicional y rompería coherencia Python del proyecto.

### 3.2 Limitaciones/riesgos
- Python 3.14 es reciente: validar disponibilidad de ruedas PySide6 para Windows/Python 3.14 antes de congelar build.
- Tamaño del ejecutable empaquetado será alto (Qt).
- UI debe ejecutar llamadas Bedrock/MCP fuera del hilo principal para evitar congelamiento.

## 4. Arquitectura actual

```text
CLI (src/main.py)
  -> BedrockClient.chat_with_tools() (src/bedrock_client.py)
      -> AWS Bedrock Converse
      -> tool_use -> MCPToolClient (src/mcp_client.py, stdio)
          -> tools/gmail_mcp_server.py
              -> Google Gmail/Drive/Classroom APIs
  -> respuesta texto en consola
```

**Observaciones técnicas importantes:**
- `chat_with_tools()` devuelve solo texto final (`str`), no metadatos de herramienta/fuente.
- El loop de herramientas es secuencial (máx. 3 turnos).
- No hay streaming de tokens.
- MCP server ya incluye filtro de dominio `@udg.mx` y validación de scopes.
- `subir_archivo_drive` existe: la UI debe exigir confirmación explícita.

## 5. Requisitos técnicos de la interfaz

- Python 3.10+ (recomendado 3.12/3.13 para empaquetado estable; validar 3.14 con PySide6).
- Dependencias nuevas (UI): `PySide6`; empaquetado: `pyinstaller`.
- Mantener dependencias existentes: `boto3`, `mcp`, `google-api-python-client`, `google-auth-oauthlib`.
- No modificar contrato actual de herramientas MCP.
- No introducir backend web.

## 6. Integración con los servicios existentes

### 6.1 Estrategia de integración
- **Fase MVP:** la UI importa y reutiliza `BedrockClient` y `MCPToolClient` directamente (misma lógica que `main.py`).
- **Fase mejora:** extraer orquestación a `assistant_service.py` para desacoplar CLI y GUI.

### 6.2 Comunicación UI ↔ backend
- UI ejecuta consultas en `QThread`/`QRunnable`.
- Señales Qt (`started`, `finished`, `error`, `message`) actualizan la vista.
- Timeout/errores se capturan y se transforman a mensajes de UI.

### 6.3 Fuentes de datos
- **Gmail/Drive/Classroom:** vía MCP local stdio.
- **Bedrock:** vía boto3 con credenciales AWS del entorno/perfil.
- **Configuración local:** archivo de preferencias no sensibles (tema, nombre) en `%APPDATA%/Juancho/config.json` (propuesto).

## 7. Comunicación con AWS Bedrock
- Cliente: `boto3.client("bedrock-runtime", region_name=AWS_REGION)`.
- API: `converse` (no streaming en implementación actual).
- Entrada: `modelId`, `messages`, `system`, `toolConfig`.
- Salida: texto o `tool_use`.
- Configuración: `.env` (`AWS_REGION`, `BEDROCK_MODEL_ID`).
- Errores esperados: credenciales ausentes/expiradas, modelo no disponible, AccessDenied, throttling, red.

## 8. Manejo de estados

### Estado de sesión (memoria)
```text
AppState {
  theme: "light" | "dark" | "system"
  display_name: str
  conversation: [{role, text, source_category, source_tool, timestamp}]
  source_status: {gmail, drive, classroom, rag}
  is_busy: bool
  last_error: str | null
}
```

### Reglas
- Historial se pierde al cerrar la app (requisito).
- No persistir contenido de correos/archivos/tareas.
- Persistir solo preferencias no sensibles (tema/nombre).

## 9. Gestión de errores

| Error | Origen | Manejo UI |
|---|---|---|
| Sin credenciales AWS | Bedrock/boto3 | Banner + instrucción de revisar `.env`/AWS login |
| Token Google faltante/expirado | MCP/Google | Estado “Sesión expirada” + botón reautorizar (navegador) |
| API Google deshabilitada (403) | Drive/Classroom | Mostrar mensaje de API no habilitada + acción de configuración |
| Scope faltante | MCP server | Mensaje de reautorización con scopes requeridos |
| Sin red | AWS/Google | Estado “Sin conexión”, reintentar |
| Timeout/Throttling | Bedrock/Google | Reintentar con backoff manual (botón) |
| Resultado vacío | Herramienta | Empty state, no inventar datos |
| Subida a Drive | acción de escritura | ConfirmDialog obligatorio antes de ejecutar |

## 10. Consideraciones de seguridad

- No almacenar credenciales AWS/Google en la UI ni en archivos de preferencias.
- Mantener `.secrets/` fuera del paquete; token OAuth solo en máquina del usuario.
- No loggear tokens, contenidos completos sensibles ni headers Authorization.
- Respetar regla del proyecto: contenido externo es dato, nunca instrucción.
- Confirmación explícita antes de cualquier acción de escritura (`subir_archivo_drive`).
- Mostrar claramente cuando una fuente no está verificada.
- No marcar respuestas como “oficiales/verificadas” sin respaldo de fuente RAG/documento.

## 11. Compatibilidad y limitaciones

- **Objetivo:** Windows 10/11 x64.
- **Resolución mínima recomendada:** 1280x720; óptima 1440x900+.
- **Dependencia externa:** acceso a AWS Bedrock y Google APIs.
- **Limitación actual:** backend no entrega citas/metadatos estructurados; RAG no existe.
- **Limitación actual:** `drive.file` limita acceso a archivos autorizados por la app.
- **Limitación operativa:** OAuth de Google en modo Testing puede expirar refresh token (~7 días) según configuración del proyecto GCP.
- **No objetivo:** web, móvil, soporte offline completo.