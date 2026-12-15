# Structure Spec — Arquitectura de la interfaz de escritorio

## 1. Propuesta de estructura de la interfaz

La aplicación será una **ventana de escritorio única (QMainWindow, PySide6)** con navegación lateral persistente y un área de contenido intercambiable (stack de vistas).

```text
MainWindow (QMainWindow)
├── Sidebar (QFrame/QListWidget)
│   ├── Inicio
│   ├── Asistente
│   ├── Fuentes
│   ├── Institucional (RAG) [deshabilitado]
│   └── Configuración
├── ContentStack (QStackedWidget)
│   ├── DashboardView
│   ├── ChatView
│   ├── SourcesView
│   ├── InstitutionalView (placeholder futuro)
│   └── SettingsView
└── StatusBar (QStatusBar)
    ├── Estado de conexión AWS/Bedrock
    ├── Estado de Google
    └── Mensaje contextual
```

## 2. Organización de módulos

```text
juancho_project/
├── src/
│   ├── main.py                 # entrypoint actual CLI (se conserva)
│   ├── bedrock_client.py       # cliente Bedrock (existente)
│   ├── mcp_client.py           # puente MCP (existente)
│   ├── persona.py              # persona/prompt (existente)
│   ├── app/                    # NUEVO: capa de aplicación desktop
│   │   ├── main_window.py      # ventana principal y navegación
│   │   ├── app.py              # bootstrap QApplication, tema, estado
│   │   ├── state.py            # estado de sesión en memoria
│   │   └── workers.py          # QThread/QRunnable para Bedrock/MCP
│   ├── ui/                     # NUEVO: vistas y componentes
│   │   ├── views/
│   │   │   ├── dashboard_view.py
│   │   │   ├── chat_view.py
│   │   │   ├── sources_view.py
│   │   │   ├── institutional_view.py
│   │   │   └── settings_view.py
│   │   ├── components/
│   │   │   ├── sidebar.py
│   │   │   ├── source_card.py
│   │   │   ├── chat_bubble.py
│   │   │   ├── status_badge.py
│   │   │   ├── empty_state.py
│   │   │   └── confirm_dialog.py
│   │   └── styles/
│   │       ├── theme.py        # tokens claro/oscuro/sistema
│   │       └── icons.py
│   └── services/               # NUEVO: adaptadores UI -> lógica existente
│       ├── assistant_service.py # orquesta Bedrock + MCP
│       ├── google_status_service.py
│       └── config_service.py   # preferencias locales no sensibles
├── tools/                      # MCP y auth existentes (sin cambio funcional)
├── tests/                      # pruebas existentes + pruebas UI/servicios
├── product.md
├── design.md
├── structure.md
├── tech.md
└── tasks.md
```

> Nota: esta estructura es una propuesta de implementación futura. En esta etapa no se crean estos archivos de código.

## 3. Componentes reutilizables

| Componente | Responsabilidad | Reutilización |
|---|---|---|
| `Sidebar` | Navegación principal y selección de módulo | Ventana principal |
| `SourceCard` | Mostrar fuente, estado, descripción y acción | Dashboard, Fuentes |
| `StatusBadge` | Estado visual (Conectado/Error/No disponible/etc.) | Cards, chat, barra de estado |
| `ChatBubble` | Render de mensaje usuario/asistente | Chat |
| `SourceTag` | Etiqueta de categoría/fuente de respuesta | Chat, resultados |
| `EmptyState` | Mensaje cuando no hay datos | Chat, Fuentes, listas |
| `ErrorBanner` | Error humano + acción de reintento | Todas las vistas |
| `ConfirmDialog` | Confirmación explícita antes de acción sensible | Subir archivo Drive |
| `LoadingIndicator` | Estado de carga no bloqueante | Chat, fuentes |

## 4. Responsabilidades de cada componente

### 4.1 Capa de presentación (`src/ui/`)
- Renderizar vistas y componentes.
- Capturar eventos de usuario.
- Mostrar estados (carga, vacío, error, éxito).
- No llamar directamente a boto3 ni a APIs de Google.

### 4.2 Capa de aplicación (`src/app/`)
- Inicializar `QApplication`, ventana, tema y estado de sesión.
- Coordinar navegación entre vistas.
- Ejecutar tareas largas en workers para no congelar la UI.
- Mantener historial de conversación en memoria (`state.py`).

### 4.3 Capa de servicios (`src/services/`)
- Adaptar la UI a la lógica existente.
- `assistant_service.py`: recibe mensaje del usuario, invoca `bedrock_client.chat_with_tools()` con tool specs MCP.
- `google_status_service.py`: verifica token/scopes y disponibilidad de MCP.
- `config_service.py`: carga/guarda preferencias no sensibles (tema, nombre visible).

### 4.4 Capa de integración existente (se reutiliza)
- `src/bedrock_client.py`: conversación con Bedrock.
- `src/mcp_client.py`: conexión stdio al servidor MCP.
- `tools/gmail_mcp_server.py`: herramientas Gmail/Drive/Classroom.
- `tools/gmail_auth.py`: OAuth por navegador externo.

## 5. Relación entre interfaz y servicios existentes

```text
[Usuario]
   ↓
[PySide6 View] -> [App/Worker] -> [AssistantService]
                                      ├── BedrockClient (existente) -> AWS Bedrock Converse
                                      └── MCPToolClient (existente) -> tools/gmail_mcp_server.py
                                                                    ├── Gmail API
                                                                    ├── Drive API
                                                                    └── Classroom API
```

### Contrato de datos recomendado (UI)
Aunque el backend actual no lo entrega completo, la UI debe esperar un objeto interno:

```text
ChatResponse {
  text: str
  source_category: "personal" | "academic" | "institutional" | "unknown"
  source_tool: str | null          # ej. "buscar_correos"
  source_label: str | null         # ej. "Gmail"
  references: []                   # futuro RAG (documento, sección, fecha, link)
  error: { code, message } | null
}
```

**Estado actual:** `chat_with_tools()` devuelve solo `str` (texto final). La UI MVP debe:
- mostrar el texto;
- inferir categoría por herramienta cuando el servicio adaptador capture la llamada MCP (mejora futura del adaptador);
- si no hay evidencia, mostrar “Fuente: no determinada”.

## 6. Separación entre presentación, lógica y acceso a datos

- **Presentación:** widgets/vistas PySide6. Sin credenciales, sin boto3, sin llamadas HTTP directas.
- **Lógica:** orquestación de conversación, reglas de confirmación, mapeo de estados UI.
- **Acceso a datos:** Bedrock (AWS) y MCP/Google (APIs). Reutiliza módulos existentes.

Reglas:
- La UI nunca lee `.secrets/token.json` directamente para mostrar secretos; solo estado.
- El adaptador MCP es el único punto de ejecución de herramientas.
- Las acciones con efecto externo (subir archivo) pasan por `ConfirmDialog`.
- Errores se normalizan a un modelo de error de UI (código, mensaje humano, acción sugerida).

## 7. Consideraciones de empaquetado (Windows)

- Punto de entrada GUI: `src/app/app.py` (futuro).
- Empaquetador: PyInstaller (`--windowed`, ejecutable Windows).
- Incluir recursos: iconos, QSS/temas, `persona.json`.
- Excluir/gestionar secretos: `.env` y `.secrets/` no deben empaquetarse dentro del ejecutable.
- Configuración de usuario en ruta escribible de Windows (ej. `%APPDATA%/Juancho/`) para preferencias no sensibles.