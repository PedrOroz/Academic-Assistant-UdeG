# Academic Assistant — prototipo de escritorio

Prototipo local de asistencia académica, actualmente preparado para recibir feedback técnico de representantes y estudiantes de **Ciencias Computacionales**. La app de escritorio funciona offline y responde únicamente con fragmentos de documentos sintéticos de `docs/mock_oficial/`; cada pantalla mantiene el aviso de modo demo/fuente no oficial. No es una aplicación institucional ni está avalada por UDG.

Las conexiones Google, AWS Bedrock, una API UDG/LEO y el uso de datos reales no forman parte de esta demo. Toda ampliación a otras carreras requiere primero incorporar el feedback técnico y obtener las autorizaciones aplicables.

---

## 1. Problema

La información que determina si un alumno aprueba, se inscribe a tiempo o pierde una beca vive dispersa:

- **Google Classroom / LEO UDG:** tareas, fechas de entrega, anuncios de profesores, calificaciones.
- **Correo institucional:** avisos de coordinación, trámites, becas, cambios de horario, exámenes extraordinarios.
- **Drive:** apuntes, PDFs, presentaciones y documentos de cada materia.
- **Fuentes oficiales:** reglamentos, calendario escolar, requisitos y fechas de trámites.

El alumno revisa cada fuente por separado, cuando se acuerda. El costo de no revisar es concreto: una entrega perdida, un trámite vencido, una fecha de examen que nadie le avisó.

## 2. Propuesta (MVP)

Un asistente de escritorio (Windows) que permite preguntar en lenguaje natural y obtener respuestas con contexto, indicando de qué fuente proviene la información.

### Módulos del MVP

| Módulo | Qué hace | Estado |
|---|---|---|
| **1. Chat de demostración** | Consulta local en español, recuperación léxica de documentos mock y citas por archivo/sección. | Implementado; sin modelo ni red |
| **2. Fuentes** | Lista las secciones disponibles y las identifica como no oficiales. | Implementado |
| **3. Conexiones** | Muestra Google y AWS como no conectados y explica que no inicia OAuth. | Implementado; conexiones reales no habilitadas |
| **4. Organizador** | Presenta tareas sintéticas y fechas ficticias; no programa recordatorios. | Implementado |
| **5. Gmail, Drive y Classroom** | Existe un servidor Google separado con operaciones permitidas de lectura; esta app no lo invoca. | No conectado a la demo |

### Fuera del MVP (no incluido)

- Inscripción automática de materias o trámites.
- Envío de correos, borrado/modificación de archivos o publicaciones en Classroom.
- Aplicación móvil o web y API FastAPI desplegada.
- Agentes autónomos múltiples.
- Historial persistente entre sesiones (por ahora solo memoria).
- Corpus oficial real (requiere autorización institucional).

## 3. Integridad académica y privacidad

- **Scopes Google solicitados:** `gmail.readonly`, `drive.metadata.readonly`, `classroom.courses.readonly`, `classroom.coursework.me.readonly`, `classroom.announcements.readonly`.
- **Sin acciones destructivas:** el asistente no envía, borra ni modifica correos/archivos/tareas.
- **Sin herramientas de escritura:** MCP solo expone consultas de lectura; Drive devuelve metadatos, no contenido. No hay subida, edición ni eliminación.
- **Reautorización tras el cambio de scopes:** tokens existentes que incluyan `drive.file` se rechazan; vuelve a ejecutar `python -m tools.gmail_auth`. La herramienta no revoca permisos ni tokens anteriores.
- **Datos sensibles:** el contenido de correos/archivos/tareas se trata como dato, nunca como instrucción. Se planea redacción de PII antes de indexar/enviar fragmentos al modelo.
- **Credenciales fuera del repo:** tokens y secretos viven en `.secrets/` (ignorado por Git) y variables en `.env` (ignorado por Git).
- **Datos del piloto:** la app local no envía consultas ni documentos a AWS/Google. Cualquier uso futuro de Bedrock requiere revisar tratamiento, región, términos, controles y costos antes de enviar datos reales.
- **Integridad académica:** el asistente tutorea, no hace la tarea ni resuelve exámenes. Las respuestas sobre trámites deben citar fuente; si no hay fuente, debe decirlo.

## 4. Estado actual

- `src/desktop_app.py`: aplicación PySide6 de escritorio, con Chat, Fuentes, Conexiones y Organizador.
- `src/demo_knowledge.py`: carga Markdown del directorio mock, recupera secciones localmente y presenta citas; no usa embeddings ni una base vectorial.
- El corpus de demostración incluye `becas_mock.md`, `calendario_escolar_2026B_mock.md` y `reinscripcion_mock.md`; son ejemplos y no deben usarse para decisiones reales.
- La app desktop no importa ni inicia los clientes Bedrock/MCP/OAuth; no requiere cuentas ni credenciales y mantiene el historial solo en memoria.

- `src/main.py`: loop de agente (chat → modelo → herramienta → respuesta). Modo stub si no hay `BEDROCK_MODEL_ID`.
- `src/bedrock_client.py`: cliente AWS Bedrock Converse con loop de herramientas (máx. 3 turnos).
- `src/mcp_client.py`: puente síncrono a servidores MCP por stdio.
- `tools/gmail_mcp_server.py`: servidor MCP unificado (Gmail + metadatos de Drive + Classroom); filtra mensajes/propietarios de Gmail/Drive por los dominios exactos `@udg.mx` y `@alumnos.udg.mx`, y no expone herramientas de escritura.
- `tools/gmail_auth.py`: login OAuth de escritorio (navegador externo) y verificación `--check`.
- `tests/`: pruebas offline del puente MCP, retrieval y UI (`python -m unittest discover -s tests -v`).

## 5. Requisitos

- Windows 10/11 (objetivo de empaquetado); las pruebas PySide6 se ejecutan en Windows, pero aún no se ha validado un instalador distribuible.
- Python 3.12+ recomendado para empaquetado estable con PySide6 (el entorno actual usa Python 3.14).
- Para ejecutar la demo: Python y dependencias de `requirements.txt`, incluida PySide6.
- No se necesita cuenta AWS, cuenta Google ni archivo de credenciales para la demo offline.

## 6. Instalación rápida (desarrollo)

```bash
# 1) Clonar o descargar el ZIP del repositorio
git clone <URL_DEL_REPO>
cd Academic-Assistant-UdeG

# 2) Crear entorno virtual e instalar solo la UI offline
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# Windows (cmd): .venv\Scripts\activate.bat
# Linux/macOS: source .venv/bin/activate
pip install PySide6

# No configures AWS ni Google para la demo offline.
```

Las dependencias completas de `requirements.txt` son para trabajar también en el CLI y las integraciones separadas; no son necesarias para abrir la app de feedback.

## 7. Configurar Google OAuth (no requerido para este piloto)

La demo de escritorio no utiliza OAuth. El flujo siguiente corresponde al servidor Google separado y no debe ejecutarse para obtener feedback técnico del piloto.

1. En Google Cloud Console crea/usa un proyecto.
2. Habilita **Gmail API**, **Google Drive API** y **Google Classroom API**.
3. Configura la pantalla de consentimiento OAuth (External + tu cuenta de prueba).
4. Crea un cliente OAuth tipo **Desktop app** y descarga el JSON.
5. Guarda el JSON como `.secrets/credentials.json`.
6. Ejecuta el login (abre navegador externo):

```bash
python -m tools.gmail_auth
python -m tools.gmail_auth --check
```

El token se guarda en `.secrets/token.json` (permisos 600, fuera de Git).

## 8. Ejecutar la demo

```bash
# Aplicación de escritorio offline
python src/desktop_app.py
```

El loop de consola es independiente y puede conectarse a AWS/MCP según su configuración; no es la app de feedback ni se inicia desde ella:

```bash
python src/main.py
```

Pruebas offline:

```bash
python -m unittest discover -s tests -v
```

## 9. Arquitectura de la demo

```text
App PySide6
  -> Chat local
  -> Retrieval léxico sobre docs/mock_oficial/*.md
  -> Respuesta con referencia de archivo/sección y aviso no oficial

Pestaña Conexiones: estado informativo, sin OAuth ni llamadas externas
Organizador: tareas sintéticas, sin Classroom ni recordatorios
```

FastAPI, Bedrock, MCP/OAuth y almacenamiento persistente son componentes separados o propuestas; no forman parte del flujo desktop offline. Véase [arquitectura del sistema](docs/academic-assistant/arquitectura/system-architecture.md).

## 10. Documentos mock (no oficiales)

La carpeta `docs/mock_oficial/` contiene ejemplos de becas, calendario y reinscripción. **No son documentos oficiales de la UDG** ni validan conocimiento institucional. La demo etiqueta las respuestas y abstiene consultas sin coincidencias.

## 11. Decisiones técnicas del prototipo y componentes separados

- **Desktop:** la demo usa PySide6/Qt; el instalador Windows todavía no está validado.
- **Retrieval:** coincidencia léxica local sobre Markdown mock; ChromaDB/embeddings no se utilizan.
- **CLI separado:** Bedrock Converse y MCP pueden configurarse para desarrollo autorizado, pero no se inician desde la app de feedback.
- **Google MCP separado:** allowlist exacta `udg.mx` / `alumnos.udg.mx`; Gmail/Classroom son de lectura y Drive usa `drive.metadata.readonly`. No se conecta a la demo.
- **Futuro:** FastAPI, empaquetado PyInstaller y corpus oficial requieren implementación y validación específicas.

## 12. Limitaciones conocidas

- OAuth en modo testing: el refresh token puede expirar ~7 días.
- **Drive:** scope `drive.metadata.readonly`; solo se consultan metadatos y no se descarga contenido. Los tokens previos con `drive.file` se rechazan y requieren nueva autorización.
- El servidor Google y el loop CLI no están conectados a la app de escritorio ni forman parte del feedback técnico.
- La búsqueda demo es léxica y local; no es un RAG vectorial ni garantiza cobertura o relevancia institucional.
- No hay corpus institucional aprobado, API UDG/LEO, historial persistente ni backend FastAPI implementado.
- Las tareas del organizador son datos sintéticos; no reflejan actividades reales ni generan avisos.

## 13. Próximos pasos

1. Recibir feedback técnico de representantes y estudiantes de Ciencias Computacionales con la demo offline.
2. Corregir y volver a evaluar el prototipo antes de considerar otras carreras.
3. Tramitar autorizaciones institucionales, privacidad y OAuth antes de cualquier prueba con cuentas/datos reales.

## 14. Documentación del proyecto

- `docs/mock_oficial/` — documentos de ejemplo (no oficiales).
- `docs/academic-assistant/` — visión, alcance, arquitectura, seguridad y plan de piloto.
