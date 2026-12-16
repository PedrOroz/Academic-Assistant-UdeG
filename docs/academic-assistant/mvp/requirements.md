# Requisitos del MVP

Los requisitos son verificables y se clasifican con MoSCoW. Para esta iteración, **Must** cubre únicamente el prototipo local de feedback técnico; las funciones de producto de fases posteriores siguen siendo propuestas. La demo inicial es una app PySide6 offline, dirigida a representantes y estudiantes de Ciencias Computacionales, sin cuentas reales ni operación institucional.

## Funcionales

| ID | Prioridad | Requisito verificable |
|---|---|---|
| FR-01 | Must | La app desktop permite consultar en español los documentos mock locales sin acceder a servicios externos. |
| FR-02 | Must | Cada fragmento recuperado identifica el archivo y la sección; la vista indica que el contenido es mock/no oficial y la consulta sin coincidencias se abstiene. |
| FR-03 | Won't (piloto técnico) | Conectar una cuenta Google mediante OAuth; cualquier integración futura exige acción explícita y revisión previa de scopes. |
| FR-04 | Won't (piloto técnico) | Consultar Gmail/Classroom o Drive desde la app. El servidor Google separado mantiene filtros exactos `udg.mx`/`alumnos.udg.mx`; Drive solo metadatos con `drive.metadata.readonly`, pero esta demo no lo invoca. |
| FR-05 | Won't (piloto técnico) | Consultar o combinar corpus personal e institucional; la demo solo usa archivos mock locales. |
| FR-06 | Futuro | Usar una fuente institucional como oficial solo después de registrar responsable, versión, vigencia, procedencia y aprobación. |
| FR-07 | Futuro | Recibir reportes de fuentes incorrectas con minimización de datos. |
| FR-08 | Futuro | Ofrecer conexión, revocación y eliminación verificables para servicios que se aprueben. |
| FR-09 | Must | La app no expone herramientas para enviar, subir, editar, borrar, inscribir o presentar trámites. |
| FR-10 | Should | Mostrar con claridad que Google y AWS están desconectados y qué corpus local respalda la demo. |
| FR-11 | Futuro | Fechas de ejemplo conservan el texto y contexto de la fuente; no se presentan como fechas vigentes oficiales. |
| FR-12 | Must | El piloto técnico se presenta en una app de escritorio PySide6 con Chat, Fuentes, Conexiones y Organizador. |
| FR-13 | Won't (ahora) | Acceder a un sistema UDG/LEO sin API/contrato, responsable y autorización institucional verificados. |
| FR-14 | Must | El organizador muestra únicamente tareas sintéticas y fechas ficticias, sin conexión a Classroom ni recordatorios autónomos. |
| FR-15 | Must | La ventana mantiene visible que se trata de una demo no oficial, desconectada y que no deben ingresarse datos personales. |

## No funcionales

| ID | Prioridad | Requisito verificable |
|---|---|---|
| NFR-01 | Futuro | Antes de un servicio multiusuario, pruebas negativas demuestran que un usuario no puede leer ni consultar datos de otro tenant mediante API, búsqueda o RAG. |
| NFR-02 | Must | El prototipo no contiene credenciales ni tokens y no realiza llamadas de red a AWS/Google. |
| NFR-03 | Futuro | Un sistema con usuarios registra eventos mínimos de seguridad sin almacenar contenido por defecto. |
| NFR-04 | Futuro | La retención y el borrado se definen y verifican según política aprobada antes de procesar datos personales. |
| NFR-05 | Must | La demo distingue fuente mock/no oficial y respuesta sin coincidencias; no etiqueta contenido como fuente institucional aprobada. |
| NFR-06 | Should | La API define límites de tamaño/tiempo para consultas, resultados recuperados y operaciones de modelo. |
| NFR-07 | Should | Pruebas de accesibilidad cubren navegación de teclado, etiquetas y contraste del cliente elegido. |
| NFR-08 | Should | Métricas operativas no incluyen prompts ni contenido personal salvo excepción documentada y aprobada. |

## Restricciones y dependencias

- OAuth de Google, scopes y verificación pública sujetos a revisión.
- Bedrock requiere confirmar región/proveedor, términos de tratamiento, controles y costos antes de enviar datos reales.
- PostgreSQL, S3, FastAPI y Docker son propuestas; PySide6 ya se usa en la demo, pero su empaquetado/soporte de producción debe validarse.
- Drive usa `drive.metadata.readonly`; no permite leer contenido ni escribir. El servidor MCP no expone herramientas de escritura.
- Los tokens anteriores que incluyan `drive.file` se rechazan y requieren volver a autorizar.
- Los dominios actuales se limitan a `udg.mx` y `alumnos.udg.mx` mediante comparación exacta; esto no acredita identidad institucional.

La app actual implementa el subconjunto Must del prototipo local; los requisitos marcados futuro o fuera del piloto no están disponibles en esta interfaz. Los [criterios de aceptación](acceptance-criteria.md) incluyen capacidades objetivo y no deben interpretarse como resultados ya verificados. Ver también [control de acceso](../seguridad/access-control.md).
