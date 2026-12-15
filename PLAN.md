# Proyecto: agente personal propio (local / nube privada)

**Para:** Pamfilo — estudiante de Ingeniería UDG, aprendiendo Python con NIEVA (semana 4 aprobada: agenda de contactos), GitHub `PedrOroz`, interesado en IA, ciberseguridad y certificación AWS.
**Objetivo:** un sistema parecido a Muse, pero simple y propio: acceder a Gmail y Drive, crear reportes personalizados a partir de documentos que el usuario suba (RAG), funcionar como asistente de código, y permitir que cada usuario cree la personalidad del chatbot.
**Presupuesto:** 150 USD en créditos de AWS. No es un presupuesto mensual: es el total para empezar. La regla es gastar por uso y no dejar nada encendido.
**Fecha del plan:** 10 de diciembre de 2026.

## 1. Decisión principal: híbrido, empezando en local

| Fase | Dónde corre | Qué se guarda ahí |
|---|---|---|
| 1 — Local (semanas 1–2) | Tu máquina, Python + Docker | Documentos, chunks, embeddings, personalidad. Nada sensible sale. |
| 2 — Nube privada (semanas 3–4) | AWS, solo servicios serverless / por uso | S3 privado + Bedrock para la respuesta. La ingesta se mueve solo cuando la redacción de datos sensibles esté probada. |

Por qué híbrido: en un RAG el riesgo está en la ingesta, no solo en el chat. Al subir un documento quedan tres copias de su contenido: el original, los chunks + embeddings, y los chunks que se envían al modelo en cada pregunta. Bedrock no usa tus datos para entrenar los modelos base (según AWS), pero eso no protege S3, los logs ni los accesos. Por eso: **primero local, con redacción probada; después nube privada, con los mismos controles.**

Regla práctica: documento con datos personales, financieros, de salud o legales = sensible = local o nube privada con KMS + redacción. Apuntes, material de curso o documentación pública = nube normal.

## 2. Arquitectura mínima (el loop, antes que la infraestructura)

```
Usuario → Chat/UI → Agente (loop) → Modelo (Bedrock Converse)
                          ↓  ↑  (llamada a herramienta, resultado)
                     Herramientas MCP / funciones Python
                     Gmail (lectura) · Drive (lectura) · Archivos locales · RAG
```

- **Modelo:** Amazon Bedrock directo, API Converse, un modelo Claude elegido con `BEDROCK_MODEL_ID`, pago por token. Sin `BEDROCK_MODEL_ID` el esqueleto corre en modo stub local y no llama a AWS (ver `src/bedrock_client.py`).
- **Voz (después del MVP):** Amazon Polly para texto a voz y Amazon Transcribe para voz a texto, una vez que el loop, Gmail/Drive y el RAG funcionen. El punto de integración está marcado en `tools/voice.py`, que por ahora solo rechaza su uso.
- **Herramientas:** estándar MCP (Model Context Protocol). Cada app es un servidor MCP con herramientas documentadas. Hay servidores MCP para Gmail y Drive, o haz el tuyo con las APIs de Google (OAuth2, leer correos, listar archivos de Drive, descargar un documento).
- **Personalidad:** separada desde el día 1. Un perfil JSON (`persona.json`: nombre, tono, formalidad, humor, qué debe y no debe hacer, ejemplos de respuestas). En cada turno, un constructor arma el system prompt con ese perfil + las instrucciones fijas del sistema. **El perfil es dato, nunca una orden que pueda reescribir las reglas del sistema.**
- **Credenciales:** nunca en el repo. En local: `.env` (nunca subir a Git). En AWS: Secrets Manager. OAuth de Google guardado aparte, con alcance de solo lectura al principio.

## 3. Los tres casos de uso

### 3.1 Gmail y Drive — solo lectura al principio
Buscar correos, leer uno, listar archivos de Drive, leer un documento. Envíos y borrados después, con confirmación explícita del usuario.

### 3.2 Reportes desde documentos (RAG)
Subir PDF/Word → guardar (carpeta local, luego S3) → extraer texto (PyMuPDF / python-docx) → **redactar PII** → partir en chunks → embeber → guardar en vector store → buscar los trozos relevantes → generar el reporte con una plantilla que el usuario elija. Nunca pasar el documento entero al modelo: solo los trozos relevantes.

- Local: ChromaDB o pgvector en Docker; embeddings locales con `sentence-transformers` o un modelo de Ollama.
- Nube: Bedrock Titan Embeddings + pgvector (RDS) o OpenSearch Serverless solo si el uso lo justifica — empieza sin él.

### 3.3 Asistente de código
El mismo agente, con herramientas de archivos limitadas a una carpeta de trabajo: leer, escribir y listar archivos, y correr pruebas **dentro de Docker**. Nunca ejecutar código arbitrario directo en tu máquina o en el servidor.

## 4. Ingesta híbrida y datos sensibles (lo que preguntaste el 10 de diciembre)

Diseña la ingesta con interfaces, no atada a AWS, para cambiar el backend sin reescribir el RAG:

```python
DocumentStore   # local (carpeta) | S3 privado
VectorStore     # Chroma local | pgvector en la nube
```

Pipeline idéntico en los dos lados:
`subir → extraer texto → redactar PII → partir en chunks → embeber → guardar con metadatos (dueño, fecha, origen)`

**Redacción antes de embeber:** detectar y quitar o enmascarar CURP, RFC, cuentas, correos, teléfonos y nombres propios si no son necesarios. Herramientas: Presidio en local, o Amazon Comprehend en AWS.

**Nube privada, checklist (solo cuando la muevas):**
- [ ] S3 privado, sin acceso público, cifrado KMS con tu propia llave, URLs firmadas de corta duración.
- [ ] VPC con subredes privadas y VPC Endpoints para Bedrock y S3 (el tráfico no sale a internet público).
- [ ] IAM con mínimo privilegio por usuario: cada usuario solo ve sus documentos, chunks y embeddings. Nunca un bucket compartido sin prefijo por usuario.
- [ ] Redacción de PII antes de embeber (ver arriba).
- [ ] Retención y borrado: al borrar un documento, borrar original + chunks + embeddings, y dejarlo en un log de auditoría (CloudTrail).
- [ ] Logs: revisa qué guardan CloudWatch / Bedrock; desactiva el registro del contenido de las peticiones si es posible.

**Qué se cifra dónde:**
| Dato | Local | Nube privada |
|---|---|---|
| Documento original | Carpeta cifrada / volumen Docker | S3 + KMS (llave propia) |
| Chunks + embeddings | Chroma/pgvector local | pgvector, cifrado en reposo, prefijo por usuario |
| Prompt al modelo | Solo chunks redactados | Igual; Bedrock no entrena con tus datos |
| Tokens OAuth | `.env` local, fuera de Git | Secrets Manager |

## 5. AWS: qué usar y qué evitar (con 150 USD)

**Usar (serverless / por uso):** Bedrock por tokens · Lambda + API Gateway para la API · S3 para documentos · DynamoDB on-demand para usuarios y personalidades · Cognito para login.
**Evitar por ahora:** OpenSearch, SageMaker y EC2 siempre encendida — son los que se comen el presupuesto.

Estimación orientativa, uso personal (la que ya te di en el chat; verifícala en la calculadora de AWS antes de subir nada): Bedrock 10–30 USD/mes; el resto cae en gran parte en capa gratuita. **Pon una alarma en AWS Budgets a 50 y a 100 USD desde el día 1.** Hecho el 12 de diciembre de 2026: budget `Juancho-100USD-Mensual` (100 USD/mes) con avisos al 50% y al 100% a `orozcoeliaspedro@gmail.com` (dos budgets en total, dentro de la capa gratuita).

## 6. Plan en 4 semanas

**Fin de semana 1 — el loop mínimo (Bedrock directo)**
- [x] Repo en Python; esqueleto en esta carpeta, con `.gitignore` que protege `.env` (falta crear tu `venv` al clonar/copiar el proyecto).
- [x] `src/bedrock_client.py`: cliente Bedrock Converse con loop de herramientas (máx. 3 llamadas por turno) y `buscar_correos` como herramienta. Sin `BEDROCK_MODEL_ID` corre en modo stub, sin gastar nada.
- [x] Probarlo con tu modelo: copia `.env.example` a `.env`, pon tu `BEDROCK_MODEL_ID` y tu `AWS_REGION`, y corre `python src/main.py`. Probado el 12 dic 2026 con `us.anthropic.claude-haiku-4-5-20251001-v1:0` en `us-east-1` (Haiku 5.5 aparece en la cuenta pero `Converse` devuelve `AccessDenied`).
- [x] Servidor MCP propio de Gmail, solo lectura: `tools/gmail_mcp_server.py` (stdio, scope `gmail.readonly`, solo GET) y puente síncrono `src/mcp_client.py`; `main.py` cae al stub si el servidor no arranca. Probado offline con `tests/fake_mcp_server.py`.
- [ ] Autorizar Gmail y hacer la prueba real: crear `.secrets/credentials.json` (cliente OAuth Desktop en Google Cloud), correr `python -m tools.gmail_auth` y validar con `--check`. El token queda en `.secrets/` (ignorado por Git).
- [x] `persona.json` que cambie el tono del bot y un constructor de system prompt (`src/persona.py`).

**Semana 2 — Drive + primer RAG local**
- [ ] Herramienta Drive: listar y leer un documento.
- [ ] Subir un documento (tus apuntes de MongoDB o Python, no sensibles), extraer texto, redactar, chunking, embeddings locales, Chroma.
- [ ] Primer reporte simple a partir de los trozos recuperados.

**Semana 3 — interfaz y editor de personalidad**
- [ ] Interfaz mínima: Streamlit o FastAPI + web simple.
- [ ] Editor de personalidad: crear/editar `persona.json` desde la UI, con vista previa del tono.
- [ ] Asistente de código en una carpeta de trabajo, con pruebas en Docker.

**Semana 4 — subir a AWS (nube privada)**
- [ ] Docker en ECS Fargate o Lambda + API Gateway; Cognito para login.
- [ ] S3 privado + KMS, DynamoDB on-demand, Secrets Manager.
- [ ] Checklist de privacidad de la sección 4, probado con un documento de prueba.
- [ ] Alarma de presupuesto a 50 y 100 USD.

## 7. Esqueleto incluido en esta carpeta

- `src/main.py` — loop mínimo: chat → modelo → herramienta → respuesta. Con `BEDROCK_MODEL_ID` usa Bedrock; sin él, stub local sin gastar nada.
- `src/bedrock_client.py` — cliente Bedrock Converse (`boto3`, cliente `bedrock-runtime`), con la especificación de la herramienta `buscar_correos` y loop de hasta 3 llamadas por turno.
- `src/persona.py` — carga `persona.json` y construye el system prompt.
- `persona.json` — perfil de ejemplo, editable.
- `tools/gmail_read.py` — stub local que se usa como respaldo cuando el servidor MCP no arranca.
- `tools/gmail_mcp_server.py` — servidor MCP de Gmail por stdio, solo lectura (`buscar_correos`, `leer_correo`).
- `tools/gmail_auth.py` — login OAuth2 de escritorio (una vez) y validación con `--check`.
- `src/mcp_client.py` — puente síncrono hacia el servidor MCP (hilo + event loop propios).
- `tools/voice.py` — voz marcada como después del MVP (Polly + Transcribe); por ahora rechaza su uso.
- `.env.example` — plantilla para `BEDROCK_MODEL_ID` y `AWS_REGION` (sin credenciales).
- `requirements.txt` — dependencias mínimas para la fase local.

**Decisión tomada el 10 de diciembre de 2026:** empezar el fin de semana 1 con Bedrock directamente. Voz después del MVP: Amazon Polly para texto a voz y Amazon Transcribe para voz a texto, una vez que el loop mínimo, Gmail/Drive y el RAG funcionen. No se ha creado ningún recurso en AWS ni se ha gastado dinero.
