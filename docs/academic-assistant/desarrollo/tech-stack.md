# Stack tecnológico

## Estado observado vs. propuesta

| Área | Estado real en el repositorio | Propuesta gradual |
|---|---|---|
| Lenguaje | Python; desarrollo documentado en Python 3.14; README recomienda Python 3.12+ para empaquetar PySide6 | Fijar versión compatible y verificar en CI/Windows |
| CLI/agente | `src/main.py`, modo stub y loop de herramientas | Mantener como prototipo/prueba hasta estabilizar contratos |
| LLM | boto3 Bedrock Converse vive en el flujo CLI; no se usa en la app desktop | Proveedor detrás de interfaz; aprobar modelo/región y privacidad antes de enviar datos |
| Integraciones | MCP stdio y Google OAuth/API en herramientas separadas; no se conectan desde el piloto desktop | Adaptadores allowlisted, credenciales per-user y scopes mínimos |
| API | FastAPI/Uvicorn declarados | FastAPI como API interna del monolito al necesitar frontera UI/servidor |
| Desktop | App PySide6 local implementada en `src/desktop_app.py` con cuatro pestañas | Mantener el piloto offline; validar accesibilidad y empaquetado Windows |
| Datos | Sin DB implementada | PostgreSQL para metadatos/tenancy cuando haya servicio compartido |
| Retrieval demo | `src/demo_knowledge.py` usa coincidencia léxica sobre Markdown mock; ChromaDB/embeddings no se usan | Evaluar RAG aprobado solo con corpus/procedencia y necesidad confirmados |
| Archivos | Sin almacenamiento de objetos desplegado | S3 solo para contenido aprobado; cifrado, lifecycle y acceso por aplicación |
| Contenedores | No hay Docker confirmado | Docker para repetibilidad/despliegue cuando operación lo justifique |
| Pruebas | `unittest` offline del puente MCP, retrieval mock y UI offscreen | Pruebas de autorización, aislamiento y recuperación formal antes de cohortes reales |
| Privacidad | Presidio declarado, no se encontró pipeline de redacción | Minimización primero; validar herramienta con medición de falsos negativos |

## Recomendación

Construir primero un monolito modular Python para que una persona pueda mantenerlo. Evitar microservicios, colas, Kubernetes y servicio multi-región antes de evidencia de carga/operación. Separar mediante contratos de módulo el proveedor LLM, repositorio de documentos, vector search, proveedores Google y autorización; sustituir implementaciones sin reescribir casos de uso.

## Decisiones económicas y riesgos

- Bedrock simplifica integración si está aprobado, pero el uso genera costo variable y envía fragmentos a un proveedor; medir costo por sesión y validar región/contrato.
- PostgreSQL puede consolidar metadatos y pgvector, reduciendo servicios, pero requiere backup, operación, tuning y controles de aislamiento.
- S3 es durable y escalable, pero añade IAM, cifrado, lifecycle, permisos y costo de solicitudes/almacenamiento.
- Docker mejora reproducibilidad, pero no constituye hardening; revisar imágenes, secretos, usuario no root, actualizaciones y escaneo.
- PySide6/Windows requiere validar compatibilidad de Python y distribución; no asumir que la dependencia basta.

## Ejecución y configuración

`.env.example` actual declara `BEDROCK_MODEL_ID` vacío y `AWS_REGION=us-east-1`; el modo stub evita AWS cuando falta el modelo. No asumir que esa región es la elegida o aprobada para un entorno real. Nunca agregar tokens, secretos OAuth ni claves AWS al repositorio.

La app de escritorio se inicia con `python src/desktop_app.py` y no requiere `.env`, AWS o Google. El cliente Bedrock/MCP del CLI es un flujo separado. Véase [guía de desarrollo](development-guide.md), [deployment](deployment.md) y [ADRs](../adr/ADR-001-backend.md).
