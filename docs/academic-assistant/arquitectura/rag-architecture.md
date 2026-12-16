# Arquitectura RAG propuesta

## Estado

`src/demo_knowledge.py` implementa retrieval léxico local de secciones Markdown mock y citas de archivo/sección para la app de feedback. No hay embeddings, ChromaDB, ingesta de archivos personales ni redacción automática de PII; las dependencias declaradas no prueban esas capacidades. Los documentos en `docs/mock_oficial/` son explícitamente no oficiales.

## Objetivo

Responder preguntas de orientación únicamente con evidencia recuperada, mostrando citas verificables y control de vigencia. Si la fuente no existe, no es autorizada o hay conflicto, abstenerse o explicar la limitación.

## Corpus separados

1. **Institucional:** fuentes publicadas por responsable autorizado, licencia/permiso documentado, versión, vigencia y estado editorial. No añadir material mock ni borradores al índice productivo.
2. **Personal:** archivos o recursos vinculados voluntariamente por un usuario. Aislamiento por `tenant_id` y `owner_user_id`; nunca reutilizar para otros usuarios ni entrenar modelos.
3. **Datos conectados:** consultas puntuales a Gmail/Classroom; no indexar por defecto. La indexación requiere propósito, consentimiento, retención y mecanismo de borrado aprobados.

## Flujo de ingesta

1. Registrar origen, propietario, autorización, clasificación y fecha.
2. Validar tipo, tamaño, malware, texto extraíble y metadatos.
3. Aplicar minimización/redacción definida para la clase de datos; medir falsos negativos y conservar originales solo si es imprescindible.
4. Segmentar preservando título, página/ubicación, sección y versión.
5. Crear embedding con modelo aprobado; documentar proveedor, región, idioma, costo y tratamiento.
6. Indexar en partición aislada con tenant/scope/owner y estado de aprobación.
7. Revisión humana y pruebas de recuperación antes de publicar corpus institucional.
8. Reindexar, invalidar cachés y retirar versiones obsoletas de manera verificable.

## Flujo de consulta

- Aplicar autorización en servidor **antes** de recuperar candidatos y volver a filtrar resultados.
- Seleccionar corpus y filtros por ámbito; nunca usar un `tenant_id` proporcionado libremente por el usuario.
- Limitar número/tamaño de fragmentos y excluir fuentes retiradas o vencidas.
- Tratar contenido recuperado como dato no confiable. Mitigar prompt injection separando instrucciones/contexto, sin herramientas sugeridas por documentos, con lista de operaciones permitidas y confirmación para cualquier futura escritura.
- Generar respuesta con IDs de evidencia estructurados; verificar que cada cita existe, pertenece al scope y respalda la afirmación.
- Umbral de confianza, reglas para fechas y política de abstención se calibran con evaluación; no presentar similitud vectorial como certeza.

## Contrato de cita sugerido

`source_id`, `title`, `source_type`, `version`, `published_at`, `valid_from`, `valid_to`, `page_or_location`, `uri`, `snippet_ref`, `tenant_id`, `scope`. La interfaz muestra lo necesario al estudiante y no expone IDs internos sensibles.

## Evaluación

Construir conjunto de preguntas aprobadas por curadores con respuesta esperada y citas gold. Medir cobertura de recuperación, precisión de citas, respuestas sin soporte, exactitud de fechas, sesgo de idioma y tasas de abstención. Evaluar por separado corpus institucional y datos personales, incluyendo intentos de prompt injection y acceso cruzado.

## Opciones tecnológicas

- **Amazon Bedrock Knowledge Bases:** opción administrada a evaluar para ingesta/recuperación si región, disponibilidad, controles de acceso, residencia, tratamiento, costos y contratos institucionales satisfacen requisitos. No es una capacidad actual confirmada.
- **PostgreSQL + pgvector:** alternativa de menor número de componentes si el equipo puede operar ingesta, embeddings, filtros y evaluación; riesgo de concentrar datos y carga operativa.
- **ChromaDB / embeddings locales:** puede servir para experimento local con datos sintéticos o personales controlados; no asumir que es apropiado para un servicio multiusuario sin pruebas de aislamiento y operación.

Comparar con un conjunto de evaluación común antes de decidir. Véase [ADR-003](../adr/ADR-003-rag.md), [diseño de datos](database-design.md) y [acceso](../seguridad/access-control.md).
