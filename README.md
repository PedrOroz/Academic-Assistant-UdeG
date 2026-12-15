# Asistente Académico UDG (MVP)

Asistente académico personal para estudiantes de la **Universidad de Guadalajara (UDG)**. Su objetivo es ayudar al alumno a consultar, en un solo lugar, información académica dispersa en **Gmail institucional, Google Drive y Google Classroom**, con permisos de **solo lectura** y consentimiento explícito.

> **Integración con LEO UDG:** este agente está diseñado para funcionar como una **integración/complemento a la plataforma LEO UDG** (el entorno académico de la Universidad de Guadalajara), no como un reemplazo. La intención es que el estudiante pueda consultar desde el asistente información y contexto de sus cursos y actividades que ya vive en el ecosistema de LEO/Google Workspace institucional.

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
| **1. Chat inteligente** | Conversación con modelo en AWS Bedrock (Claude Haiku 4.5), historial en memoria de sesión, respuestas con etiqueta de fuente. | Parcial (loop + Bedrock funcionan) |
| **2. Conexión académica** | Consulta Gmail, Google Drive y Google Classroom (cursos, tareas, anuncios, entregas) con OAuth de solo lectura por alumno. | Parcial (Gmail MCP listo; Classroom/Drive en esquema) |
| **3. Información universitaria** | Responde preguntas sobre trámites/calendario desde un corpus documental. **Por ahora usa documentos MOCK (no oficiales)** y el chat lo aclara. | Mock / planificado |
| **4. Organizador académico** | Resumen semanal de entregas próximas, correos importantes y fechas críticas. | Planificado |
| **5. Perfil y conexiones** | Nombre de saludo, tema claro/oscuro/sistema, estado de conexiones Google, reautorización por navegador externo. | Planificado |

### Fuera del MVP (no incluido)

- Inscripción automática de materias o trámites.
- Envío de correos, borrado/modificación de archivos o publicaciones en Classroom.
- Aplicación móvil o web.
- Agentes autónomos múltiples.
- Historial persistente entre sesiones (por ahora solo memoria).
- Corpus oficial real (requiere autorización institucional).

## 3. Integridad académica y privacidad

- **Solo lectura, garantizado por alcance OAuth** (no solo por código): `gmail.readonly`, `drive.file`, `classroom.courses.readonly`, `classroom.coursework.me.readonly`, `classroom.student-submissions.me.readonly`, `classroom.announcements.readonly`, `classroom.courseworkmaterials.readonly`, `classroom.topics.readonly`.
- **Sin acciones destructivas:** el asistente no envía, borra ni modifica correos/archivos/tareas.
- **Confirmación antes de escribir:** cualquier acción de subida a Drive requiere confirmación explícita del usuario.
- **Datos sensibles:** el contenido de correos/archivos/tareas se trata como dato, nunca como instrucción. Se planea redacción de PII antes de indexar/enviar fragmentos al modelo.
- **Credenciales fuera del repo:** tokens y secretos viven en `.secrets/` (ignorado por Git) y variables en `.env` (ignorado por Git).
- **Sin entrenamiento con datos del alumno:** se usa Amazon Bedrock (API); aun así se minimiza lo enviado (fragmentos relevantes, no documentos completos).
- **Integridad académica:** el asistente tutorea, no hace la tarea ni resuelve exámenes. Las respuestas sobre trámites deben citar fuente; si no hay fuente, debe decirlo.

## 4. Estado actual (lo que ya funciona)

- `src/main.py`: loop de agente (chat → modelo → herramienta → respuesta). Modo stub si no hay `BEDROCK_MODEL_ID`.
- `src/bedrock_client.py`: cliente AWS Bedrock Converse con loop de herramientas (máx. 3 turnos).
- `src/mcp_client.py`: puente síncrono a servidores MCP por stdio.
- `tools/gmail_mcp_server.py`: servidor MCP unificado (Gmail + Drive + Classroom) con filtro de dominio `@udg.mx` y solo lectura.
- `tools/gmail_auth.py`: login OAuth de escritorio (navegador externo) y verificación `--check`.
- `tests/`: pruebas offline del puente MCP (`python -m unittest discover -s tests -v`).
- Especificaciones de producto/diseño/arquitectura/tareas: `product.md`, `design.md`, `structure.md`, `tech.md`, `tasks.md`.

## 5. Requisitos

- Windows 10/11 (objetivo de empaquetado). Desarrollo actual probado en Linux.
- Python 3.12+ recomendado para empaquetado estable con PySide6 (el desarrollo actual usa Python 3.14; validar ruedas de PySide6 en Windows antes del build).
- Cuenta AWS con acceso a Bedrock y modelo habilitado.
- Cuenta institucional Google (`@alumnos.udg.mx` / `@udg.mx`) para OAuth.

## 6. Instalación rápida (desarrollo)

```bash
# 1) Clonar o descargar el ZIP del repositorio
git clone <URL_DEL_REPO>
cd juancho_project

# 2) Crear entorno virtual e instalar dependencias
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# Windows (cmd): .venv\Scripts\activate.bat
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

# 3) Configurar variables de entorno
# Windows (PowerShell): Copy-Item .env.example .env
# Linux/macOS: cp .env.example .env
# Edita .env y define:
#   BEDROCK_MODEL_ID=us.anthropic.claude-haiku-4-5-20251001-v1:0
#   AWS_REGION=us-east-1

# 4) Configurar credenciales AWS (no van en .env)
aws configure
```

## 7. Configurar Google OAuth (modo testing)

> El token de Google puede funcionar en **modo testing** para la demo. En modo testing, el refresh token puede expirar aproximadamente cada 7 días; si eso pasa, vuelve a ejecutar el login.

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

## 8. Ejecutar

```bash
# Chat por consola (funciona hoy)
python src/main.py
```

Comandos útiles durante el desarrollo:

```bash
# Validar token Google
python -m tools.gmail_auth --check

# Pruebas offline (sin Gmail/Bedrock)
python -m unittest discover -s tests -v
```

## 9. Arquitectura (MVP)

```text
Alumno (Windows, app de escritorio)
  -> UI PySide6 (navegación, chat, fuentes, configuración)
  -> Backend FastAPI (orquestación local / servicio)
  -> Agente (loop) + Persona + Reglas de integridad
  -> AWS Bedrock Converse (modelo)
  -> Herramientas MCP (solo lectura, @udg.mx)
      -> Gmail API
      -> Google Drive API
      -> Google Classroom API (incl. entregas del alumno)
  -> RAG local (ChromaDB + embeddings + redacción PII)
      -> Corpus personal (apuntes del alumno)
      -> Corpus oficial MOCK (documentos de ejemplo, NO oficiales)
```

## 10. Documentos mock (no oficiales)

La carpeta `docs/mock_oficial/` contiene documentos de ejemplo para demostrar el flujo de RAG de trámites/calendario. **No son documentos oficiales de la UDG**. Cualquier respuesta basada en estos mocks debe mostrarse con la advertencia: *"Fuente: documento de ejemplo (mock), no oficial"*.

## 11. Decisiones técnicas

- **Desktop:** PySide6 (Qt). Validar ruedas para Python en Windows antes de empaquetar.
- **Backend:** FastAPI para separar UI de la lógica.
- **Modelo:** `us.anthropic.claude-haiku-4-5-20251001-v1:0` en `us-east-1` (Haiku 4.5). Nota: Haiku 5.5 aparece en catálogo pero `Converse` devuelve `AccessDenied` en esta cuenta.
- **MCP:** servidores stdio de solo lectura; filtro de dominio `@udg.mx`.
- **Classroom:** incluye `classroom.student-submissions.me.readonly` para consultar entregas del alumno.
- **Empaquetado:** PyInstaller (Windows).

## 12. Limitaciones conocidas

- OAuth en modo testing: el refresh token puede expirar ~7 días.
- `drive.file` solo accede a archivos abiertos/creados/autorizados por la app.
- El backend actual devuelve texto final, no metadatos estructurados de citas/fuentes (mejora pendiente).
- El corpus institucional es mock (no oficial) hasta contar con autorización.
- No hay persistencia de historial entre sesiones (solo memoria).

## 13. Roadmap corto

1. Completar servidores MCP separados de Classroom y Drive (esqueletos incluidos).
2. Interfaz de escritorio PySide6 (Dashboard, Chat, Fuentes, Configuración).
3. Backend FastAPI.
4. RAG personal + corpus oficial mock con citas.
5. Empaquetado Windows y piloto (20–30 alumnos).

## 14. Documentación del proyecto

- `PLAN_ASISTENTE_UDG.md` — plan reformulado del asistente académico UDG.
- `product.md` — visión y requisitos de producto.
- `design.md` — UX/UI y sistema visual.
- `structure.md` — arquitectura propuesta de la interfaz.
- `tech.md` — decisiones técnicas.
- `tasks.md` — tareas e hitos.
- `docs/mock_oficial/` — documentos de ejemplo (no oficiales).
