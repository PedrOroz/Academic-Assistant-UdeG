# Diseño multi-tenant

## Objetivo y estado

El repositorio es un prototipo local de usuario individual; no implementa tenancy, usuarios de servidor ni autorización multiusuario. Este documento define un modelo futuro que debe probarse antes de hospedar información educativa.

## Modelo de ámbitos

- **Tenant raíz:** universidad u organización aprobada.
- **Subámbitos institucionales:** centro universitario y carrera/programa, con relación padre-hijo autorizada.
- **Privado:** datos de cada estudiante aislados por `owner_user_id`, aunque compartan tenant raíz, centro o carrera.
- **Administrador:** rol operativo con privilegios explícitos, temporales y auditables; no adquiere por defecto acceso a contenido privado.

Cada recurso tiene `tenant_id` obligatorio y, cuando es privado, `owner_user_id`. Los documentos institucionales identifican scope publicable. Un recurso puede pertenecer a un tenant y scope institucional sin que todos los usuarios puedan editarlo.

## Autenticación y autorización

1. Validar token de identidad emitido por proveedor aprobado; no confiar en email recibido en el body.
2. Resolver `user_id`, tenant y memberships desde registros del servidor.
3. Autorizar cada acción con combinación de recurso, acción, scope, rol, owner y estado.
4. Denegar por defecto ante identidad, tenant o permiso faltante.
5. Revalidar autorización en búsquedas vectoriales, descargas, cachés, exportación y tareas asíncronas.

`tenant_id` de petición se puede usar como selector solo si se compara con memberships verificadas. Nunca aceptar que el cliente defina su propia pertenencia o un `owner_user_id` ajeno.

## Defensa en profundidad

- Separación lógica obligatoria en consultas y claves foráneas; cifrado/transporte seguro.
- RLS en PostgreSQL como control adicional, no reemplazo del control de aplicación. Contexto de sesión se establece desde backend autenticado por transacción, con pooler que limpie estado y pruebas de fuga.
- Vector store particionado o filtro obligatorio por tenant/scope/owner, más verificación de resultados en API.
- Cache key incluye tenant, owner, scope, permisos y versión; purgar al revocar acceso.
- Bóveda de tokens por usuario; no credenciales compartidas.
- Auditoría de rol/permiso concedido, elevado, usado o revocado.
- Pruebas adversariales para IDOR, SQL injection, prompt injection, caché compartida y cambio de tenant.

## Administración de corpus y roles

Un curador de centro/carrera puede proponer o aprobar documentos solo dentro de su scope y según separación de funciones. La aplicación publica versión inmutable con trazabilidad; quien consulta no puede elevar permisos por instrucción conversacional. Soporte solo accede a contenido mediante procedimiento justificado, consentido/permitido y auditado.

## Cuentas externas Google

Cada conexión OAuth pertenece a un usuario y a sus recursos; autorización de producto no se delega a la cuenta del servicio. Guardar credencial cifrada en vault, registrar scopes aprobados, rotar y revocar individualmente. No indexar información personal en corpus común ni reutilizarla para ranking global.

## Riesgos y aceptación

El aislamiento debe verificarse con dos o más tenants y usuarios, en API, DB, RAG, workers, cachés, exportación y logs. Ninguna arquitectura declarativa prueba seguridad: se requieren pruebas negativas, revisión de código/configuración y, antes de producción, evaluación independiente. Ver [access-control.md](../seguridad/access-control.md), [database-design.md](database-design.md) y [privacy.md](../seguridad/privacy.md).
