# Historias de usuario

Las historias describen el producto propuesto. Los criterios son resúmenes; los [criterios de aceptación](acceptance-criteria.md) son la referencia detallada.

## Épica A — Consulta transparente

### US-01 — Consultar actividad propia
**Como** estudiante, **quiero** preguntar por una tarea o aviso de mis cursos, **para** encontrar la información sin revisar cada curso manualmente.

- Si conecté Classroom y autorizo el acceso, la respuesta usa únicamente mis cursos visibles.
- Cada tarea/anuncio citado enlaza al recurso de origen o informa que no hay enlace.
- Sin conexión o sin resultado, el sistema informa el límite y no inventa datos.

### US-02 — Entender una respuesta
**Como** estudiante, **quiero** distinguir la síntesis del documento original, **para** verificar fechas y requisitos.

- La respuesta identifica fuente, fecha/versión disponible y estado oficial/personal/mock.
- Puedo abrir la fuente original.
- Si dos fuentes discrepan, se muestran ambas y no se elige una sin criterio aprobado.

## Épica B — Consentimiento y privacidad

### US-03 — Conectar Google con información clara
**Como** estudiante, **quiero** ver qué permisos solicita la conexión, **para** aceptar solo si entiendo el alcance.

- Antes de redirigirme se muestran servicios y scopes solicitados en lenguaje claro.
- Si los scopes exceden lo aprobado, la conexión se rechaza o se suspende.
- Se informa que Drive solo consulta metadatos con `drive.metadata.readonly` y no lee contenido ni escribe archivos.
- Si el token existente conserva `drive.file`, la conexión lo rechaza y solicita volver a autorizar.

### US-04 — Desconectar y eliminar
**Como** estudiante, **quiero** revocar la conexión y solicitar borrado, **para** recuperar control de mis datos.

- Puedo desconectar desde configuración.
- La revocación invalida el acceso futuro del sistema.
- El sistema confirma qué datos se borraron y cuáles requieren acción del proveedor o una excepción legal documentada.

## Épica C — Fuentes institucionales

### US-05 — Consultar una fuente oficial validada
**Como** estudiante, **quiero** consultar un calendario o reglamento vigente, **para** obtener orientación basada en material aprobado.

- Solo se recuperan documentos aprobados, vigentes y versionados.
- Cada cita lleva a un fragmento/página o referencia verificable.
- Si solo hay mocks, aparece advertencia inequívoca de “ejemplo no oficial”.

### US-06 — Reportar una fuente incorrecta
**Como** estudiante, **quiero** reportar una cita desactualizada, **para** que el responsable revise el documento.

- El reporte contiene el identificador de fuente y la categoría elegida.
- El reporte no expone automáticamente el contenido de mi correo o conversación.
- El usuario recibe confirmación y un estado de revisión cuando exista el proceso.

## Épica D — Operación y aislamiento

### US-07 — Administrar un tenant delimitado
**Como** responsable autorizado, **quiero** gestionar solo los documentos de mi ámbito, **para** mantener un corpus confiable.

- Mi rol y ámbito son verificados por el servidor en cada operación.
- No puedo consultar datos privados de estudiantes ni de otros centros por pertenecer a un rol institucional.
- Toda aprobación o retiro de documentos queda auditado.

### US-08 — Probar el prototipo sin exponer datos
**Como** desarrollador, **quiero** usar modo stub y fixtures sintéticos, **para** validar el loop sin credenciales ni datos reales.

- El modo stub no llama a AWS ni a Google.
- Tests offline no requieren credenciales reales.
- Datos sintéticos se etiquetan como tales y no se mezclan con corpus oficial.

## Fuera del MVP

Como estudiante no pediré al asistente que entregue tareas, envíe correos, suba archivos, modifique Classroom, se inscriba o realice trámites. Cualquier futura historia de escritura requiere decisión explícita, autorización y controles independientes.
