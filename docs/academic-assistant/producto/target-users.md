# Usuarios objetivo y roles

## Usuario objetivo del producto

Estudiantes de licenciatura de la UDG que usan servicios Google para su actividad académica y desean consultar fuentes en español. Gmail y Drive filtran por los dominios exactos `udg.mx` y `alumnos.udg.mx`, pero esa allowlist no valida por sí sola la identidad universitaria ni acredita autorización institucional. La elegibilidad de un piloto deberá definirse con la institución.

| Rol propuesto | Necesidad | Acceso futuro previsto | Restricción |
|---|---|---|---|
| Estudiante | Consultar actividad propia y documentos autorizados | Tenant personal y conexiones OAuth propias | Sin ver datos de otros estudiantes |
| Responsable de centro | Gestionar configuración o corpus de su ámbito | Solo si existe delegación formal y necesidad comprobada | No equivale a acceso automático a datos individuales |
| Responsable de carrera | Mantener información curada para su programa | Corpus institucional aprobado y versionado | Sin editar datos privados |
| Administrador de plataforma | Operar disponibilidad, políticas y soporte | Metadatos operativos mínimos | Acceso al contenido sujeto a proceso excepcional auditado |
| Curador/autor de fuente (futuro) | Revisar vigencia, procedencia y correcciones | Flujo editorial delimitado | No publicar sin aprobación institucional |

Estos son roles objetivo de diseño, no usuarios/cuentas configurados hoy. El producto no presupone jerarquía ni sistema de identidad institucional disponible.

## Cohorte del feedback técnico inicial

La primera ronda se dirige únicamente a representantes y estudiantes de Ciencias Computacionales para evaluar navegación y claridad técnica de la demo offline. No requiere cuenta institucional ni acceso a datos personales. Otras carreras se consideran después de corregir el prototipo a partir de ese feedback y conseguir las autorizaciones aplicables.

## Tareas del usuario estudiante

- Encontrar una tarea o anuncio en los cursos visibles para su cuenta.
- Consultar un correo relevante de su propia cuenta.
- Comprender una regla publicada con referencia a su documento oficial.
- Revisar permisos concedidos, conexión y datos retenidos.
- Reportar una fuente incorrecta o desactualizada.

## Necesidades transversales

- Español claro y lenguaje académico accesible.
- Uso con teclado y compatibilidad con tecnologías de asistencia.
- Citas legibles, enlaces a la fuente y marca de fecha/estado.
- Aviso claro cuando una fuente es mock, antigua o no disponible.
- Control de conexión, revocación y eliminación.

## Anti-personas / accesos no admitidos

- Un estudiante intentando consultar expedientes de otra persona.
- Un agente que ejecuta acciones administrativas sin revisión.
- Un administrador con acceso indiscriminado al contenido.
- Un usuario que interpreta el asistente como autoridad oficial.

## Validación pendiente

El feedback técnico inicial no es un piloto institucional ni incluye otras carreras. Las evaluaciones posteriores requieren aprobación para reclutamiento, datos, accesibilidad y protocolo antes de una cohorte más amplia. Véase [plan piloto](../mvp/pilot-plan.md) y [control de acceso](../seguridad/access-control.md).
