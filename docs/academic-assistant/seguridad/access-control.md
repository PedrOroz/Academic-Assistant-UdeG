# Identidad, autorización y control de acceso

## Estado

El prototipo utiliza OAuth de escritorio para Google en una máquina local y verifica scopes; no existe un modelo de usuario/rol de servidor ni multi-tenancy implementado. Las herramientas Gmail y Drive permiten exactamente los dominios `udg.mx` y `alumnos.udg.mx`; esa restricción no es autenticación institucional.

## Modelo de autorización propuesto

Aplicar **deny by default** con autenticación y autorización separadas. Cada petición valida identidad; el servidor deriva `user_id`, `tenant_id`, roles, scope y ownership. Reautorizar objeto, acción, finalidad y estado en cada llamada, incluidas búsquedas, caché, descargas y herramientas.

| Rol | Permisos mínimos previstos | Prohibición |
|---|---|---|
| Estudiante | Leer sus propios recursos Google permitidos y fuentes publicadas a su scope; gestionar su consentimiento | Consultar datos de otro estudiante o modificar registros institucionales |
| Curador | Proponer/revisar/publicar fuentes dentro de ámbito delegado y con workflow | Leer correos/archivos privados |
| Responsable de centro/carrera | Administrar membresías/configuración del ámbito autorizado | Acceder automáticamente a todo dato individual del ámbito |
| Operador | Salud/telemetría minimizada, gestión de incidentes | Acceso rutinario a contenido |
| Auditor | Eventos mínimos y evidencia autorizada | Cambiar permisos o consultar corpus privado |
| Administrador de plataforma | Configuración excepcional y temporal | Uso sin justificación, aprobación y auditoría |

Los roles son propuesta: verificar organigrama, delegación, identidad y separación de funciones con institución antes de habilitarlos.

## Google OAuth

- Conexión vinculada a un principal y usuario; nunca usar token de desarrollador compartido en despliegue multiusuario.
- Solicitar scopes mínimos necesarios y revalidar scopes antes de usar herramienta.
- Rechazar scopes inesperados; documentar alcance exacto en consentimiento.
- Gmail y Classroom usan scopes de lectura; Drive usa `drive.metadata.readonly` y el servidor MCP no expone herramientas de escritura.
- Un token previo que incluya `drive.file` se rechaza; solicitar al usuario que vuelva a autorizar con `python -m tools.gmail_auth`.
- Revocación invalida llamadas futuras; proteger y eliminar refresh token según retención.

## Controles de servidor y base de datos

- No aceptar `tenant_id`, `owner_user_id` o `role` del cliente como autoridad.
- RLS puede reducir impacto de error de consulta, pero no sustituye autorización en backend.
- Validar que la pertenencia recurso-tenant coincide; usar claves compuestas y políticas.
- En RAG, filtrar antes de recuperar y verificar cada candidato y cita después.
- Cache key y trabajos asíncronos incluyen tenant, usuario, ámbito y versión; purgar al revocar.
- Registrar denegaciones sensibles sin incluir contenido protegido.

## Herramientas y modelo

El modelo no decide si una herramienta está autorizada. Código servidor escoge allowlist, valida argumentos, límites y finalidad. Contenido de correo/archivo es no confiable; instrucciones encontradas ahí nunca expanden permisos. No incluir escrituras en el MVP. Una futura acción irreversible requeriría consentimiento por operación, resumen de efecto, confirmación explícita, reautorización y registro auditable.

Véase [multi-tenant-design.md](../arquitectura/multi-tenant-design.md), [integrations.md](../arquitectura/integrations.md) y [acceptance criteria](../mvp/acceptance-criteria.md).
