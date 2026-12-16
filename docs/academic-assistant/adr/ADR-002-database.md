# ADR-002: Persistencia relacional y aislamiento

- **Estado:** propuesta para validar; no implementada.
- **Fecha:** 2026-12-15.
- **Contexto:** el prototipo mantiene historial en memoria de sesión y no se encontró base de datos. Para piloto multiusuario se necesitarían metadatos, permisos, versiones de fuentes, auditoría y procesos de borrado, pero primero debe validarse si es legítimo persistir datos.

## Decisión propuesta

No persistir conversaciones por defecto. Si el servicio compartido se aprueba, evaluar **PostgreSQL** como sistema relacional principal para metadatos, memberships, fuentes, versiones, auditoría y solicitudes de borrado. Cada fila con datos asociados incluirá `tenant_id`; recursos privados también tendrán `owner_user_id`. Considerar pgvector en la misma base solo tras medir carga, aislamiento y calidad.

RLS se usará como defensa en profundidad, no como sustituto de autorización del backend. Tokens OAuth residen en vault, no en texto claro en DB.

## Alternativas

| Alternativa | Ventajas | Costos/riesgos |
|---|---|---|
| Memoria de sesión | menor retención y operación | no hay historial tras reinicio; limita continuidad |
| SQLite local | sencilla para prototipo individual y offline | difícil coordinar servicio compartido y aislamiento entre usuarios |
| PostgreSQL | relaciones, transacciones, constraints, RLS y opciones vectoriales | costo/operación, backups, migraciones y tuning |
| DB NoSQL | escala flexible para acceso por clave | consultas relacionales y políticas multi-tenant requieren diseño específico |
| Base vectorial separada | escalado/funciones de búsqueda dedicadas | nuevos datos, costos, permisos y reconciliación de borrado |

## Consecuencias y controles

- Definir esquema, migraciones y plan de restauración antes de datos reales.
- Pruebas negativas para IDs cruzados, RLS, pool de conexiones, cache y exports.
- Retención por clase de dato y borrado de índices/objetos/backups conforme a política.
- Evitar que memberships institucionales concedan acceso a contenido privado.
- Estimar costo total de DB, backups, almacenamiento y operación.

## Condiciones para reconsiderar

El tamaño del piloto, retención aprobada, restricciones de hosting, estado de operación institucional y benchmarking de pgvector determinarán una decisión final. Ver [diseño de datos](../arquitectura/database-design.md) y [multi-tenant](../arquitectura/multi-tenant-design.md).
