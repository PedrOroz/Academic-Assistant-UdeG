# Diseño de datos propuesto

## Principios

- PostgreSQL como sistema relacional inicial propuesto, no instalado ni implementado actualmente.
- Registrar `tenant_id` en cada registro con datos de usuario, fuente, conversación o índice.
- Para datos personales añadir `owner_user_id` y `scope='private'`; pertenecer al mismo tenant nunca implica acceso entre estudiantes.
- Separar corpus institucional curado de corpus/conexiones personales mediante scope, credenciales y rutas de consulta.
- Guardar referencias y metadatos; almacenar contenido fuente solo si el propósito, retención y autorización lo permiten.
- No guardar tokens OAuth en tablas sin cifrado administrado ni prompts completos en auditoría.

## Entidades conceptuales

| Entidad | Campos clave | Propósito |
|---|---|---|
| `tenant` | `id`, `kind`, `parent_id`, `status` | Institución y ámbitos organizativos subordinados |
| `user` | `id`, `issuer`, `subject`, `status` | Identidad externa estable; minimizar atributos |
| `membership` | `tenant_id`, `user_id`, `role`, `scope_id`, `status` | Pertenencia y rol explícitamente asignados |
| `oauth_connection` | `tenant_id`, `owner_user_id`, `provider`, `scopes`, `status`, `vault_ref` | Referencia a secreto gestionado; no token en claro |
| `source` | `tenant_id`, `scope`, `owner_user_id`, `origin`, `approval_status` | Procedencia, tipo, responsable y estado |
| `document_version` | `tenant_id`, `source_id`, `version`, `valid_from/to`, `checksum`, `status` | Historial de vigencia y publicación |
| `document_chunk` | `tenant_id`, `source_id`, `version_id`, `scope`, `owner_user_id`, `content_ref` | Unidad de recuperación y referencia de contenido |
| `conversation` | `tenant_id`, `owner_user_id`, `created_at`, `expires_at` | Conversación temporal si se habilita persistencia |
| `citation` | `tenant_id`, `conversation_id`, `source_id`, `version_id`, `chunk_id` | Trazabilidad de evidencia |
| `audit_event` | `tenant_id`, `actor_id`, `action`, `resource_ref`, `result`, `occurred_at` | Registro mínimo de acciones y accesos |
| `deletion_request` | `tenant_id`, `owner_user_id`, `status`, `completed_at` | Seguimiento auditable de revocación/eliminación |

Las entidades son un modelo lógico inicial; revisar cardinalidades, campos regulatorios y retención antes de migrar datos reales.

## Restricciones e índices

- Claves compuestas o políticas de unicidad que incluyan `tenant_id` para evitar referencias cruzadas.
- Claves foráneas que aseguren que fuente, documento, conversación y cita pertenecen al mismo tenant y ámbito.
- Índices B-tree para `tenant_id`, `owner_user_id`, estado y vigencia; índice vectorial separado por corpus o con filtro de tenant obligatorio.
- No permitir búsqueda de documento si falta filtro de tenant y scope; fallar de forma cerrada.
- Política RLS por tabla como capa adicional; el contexto por conexión/transacción debe establecerse desde código servidor autenticado y limpiarse al finalizar.
- Copias de seguridad cifradas, acceso limitado, retención y borrado verificables.

## Tokens y archivos

`vault_ref` apunta a una bóveda de secretos; la clave maestra y rotación no viven en PostgreSQL. Evitar copias de refresh token en cache, eventos o backups no protegidos. Para documentos, almacenar objeto con clave opaca y política de acceso, no ruta pública; registrar checksum y procedencia. El acceso a S3 (si se adopta) se decide por autorización de aplicación y credenciales de servicio mínimas.

## Persistencia conversacional

El prototipo actual mantiene historial solo en memoria de sesión. El MVP debe mantenerlo en memoria si no se ha aprobado persistencia; si se implementa almacenamiento, debe ser opt-in o claramente informado, con expiración breve y eliminación por usuario. El cuerpo de conversación no debe aparecer en auditoría operativa.

## Alternativas y decisiones

SQLite puede bastar para un prototipo local de usuario único; PostgreSQL se propone cuando haya servicio compartido, integridad relacional y control multi-tenant. El vector store puede comenzar con pgvector si evaluación de carga y operación lo permite, o con servicio separado si las necesidades lo justifican. Ver [ADR-002](../adr/ADR-002-database.md), [RAG](rag-architecture.md) y [privacidad](../seguridad/privacy.md).
