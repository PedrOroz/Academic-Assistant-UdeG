# Integraciones y límites de confianza

## Google Workspace

La app desktop del piloto técnico no inicia OAuth ni invoca este servidor; las conexiones Google descritas aquí pertenecen al flujo CLI separado y no están habilitadas para feedback con estudiantes.

**Comprobado:** `tools/gmail_auth.py` implementa OAuth de escritorio y guarda token en `.secrets/`; existe comprobación de scopes. Los scopes actuales son `gmail.readonly`, `drive.metadata.readonly` y los tres permisos Classroom de solo lectura requeridos por los métodos existentes: cursos, tareas y anuncios. No se piden scopes para entregas, materiales o temas, que no tienen herramientas implementadas. El servidor MCP expone búsqueda/lectura de Gmail, metadatos de Drive y consultas de Classroom. No expone subida, edición o eliminación. `src/main.py` conecta MCP por stdio, pero usa `gmail_read.py` como herramienta local cuando el servidor no está disponible.

Drive solo devuelve metadatos; no descarga contenido. El scope anterior `drive.file` queda fuera de los scopes aceptados: los tokens existentes que lo incluyan se rechazan y el usuario debe volver a autorizar con `python -m tools.gmail_auth`. El proceso no intenta revocar permisos o tokens anteriores. La aprobación de Google/OAuth y el propósito aún requieren revisión.

El servidor compara el dominio completo y solo permite `udg.mx` o `alumnos.udg.mx` tanto en consultas y validación de mensajes como en propietarios de Drive. Este filtro no verifica identidad institucional; mantener autenticación separada y pruebas negativas para dominios parecidos.

## AWS Bedrock

`src/bedrock_client.py` usa la API Converse de boto3 con `BEDROCK_MODEL_ID` y `AWS_REGION`; `.env.example` contiene esas variables y modo stub si el modelo no está definido. Credenciales AWS se esperan del entorno/CLI, no del archivo de código. Región y modelo configurados en una demostración no determinan región de producción ni aprobación de tratamiento.

Antes de enviar datos reales, verificar región aprobada, acceso, términos, controles de retención/registro, tratamiento por proveedor, costo, guardrails disponibles y política institucional. Enviar fragmentos mínimos y no asumir que “sin entrenamiento” equivale a ausencia de procesamiento o retención.

## UDG / LEO

No se encontró API, contrato ni autenticación institucional comprobados. Cualquier integración es **hipotética** y condicionada a API documentada, contrato, autorización, propietario institucional, evaluación de seguridad y entorno de prueba. No automatizar scraping ni asumir endpoints.

## Adaptadores MCP

MCP local por stdio evita exponer un puerto de red en el prototipo, pero no es por sí solo un límite de autorización: proceso/herramienta pueden acceder a datos y ejecutar operaciones. Aplicar allowlist de nombres/esquemas; validar argumentos; limitar timeout, resultados y datos; autorizar cada llamada; registrar propósito; aislar proceso y secretos; inspeccionar actualizaciones de servidor. Ningún texto del modelo debe ampliar permisos.

## Fallos, disponibilidad y revocación

- Si un proveedor falla, mostrar error, no fabricar resultados ni cambiar silenciosamente a fuente menos confiable.
- Tokens OAuth por usuario en vault, con scopes mínimos, rotación, expiración y revocación.
- Evitar que credenciales compartidas o de desarrollador se usen en servicio multiusuario.
- El servidor MCP actual solo expone herramientas de lectura; cualquier futura escritura requerirá decisión separada, alcance OAuth nuevo y autorización explícita.

Véase [política de seguridad](../seguridad/security-policy.md), [multi-tenant](multi-tenant-design.md) y [decisión backend](../adr/ADR-001-backend.md).
