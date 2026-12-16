# Política de seguridad propuesta

## Alcance y estado

Esta política es una propuesta para diseño y piloto; no es una política aprobada por la UDG. La app PySide6 actual funciona offline y no inicia OAuth, Bedrock ni MCP. En un flujo CLI separado, existe OAuth local en `.secrets/` y un servidor MCP Google por stdio; Drive solicita solo metadatos mediante `drive.metadata.readonly` y no se exponen herramientas de escritura. No hay autenticación de servidor ni autorización multiusuario. La demo técnica no procesa datos personales ni habilita una operación institucional.

## Objetivos

- Confidencialidad de datos personales/educativos y separación entre usuarios.
- Integridad y autenticidad de fuentes citadas.
- Disponibilidad razonable sin automatizar tareas críticas.
- Minimización, trazabilidad y respuesta verificable a incidentes.

## Amenazas principales

| Amenaza | Control requerido |
|---|---|
| Lectura cruzada entre estudiantes/tenants | autorización servidor por solicitud, aislamiento DB/vector/cache, pruebas negativas |
| OAuth/token comprometido | scopes mínimos, vault por usuario, cifrado, rotación, revocación y alerta |
| Prompt injection en correos/documentos | tratar contenido como dato, separar contexto, no aceptar instrucciones de herramientas desde fuentes |
| Acción inadvertida de modelo | allowlist, herramientas de solo lectura, validación de esquema y límites; sin herramientas de escritura |
| Fuente falsa o vencida | curador, versión/vigencia, atribución, retiro y abstención |
| Exposición por logs/telemetría | no registrar contenido ni tokens por defecto; acceso limitado y retención |
| Abuso/costo del modelo | cuota por usuario/tenant, límites de tokens, timeout, alertas y parada |
| Compromiso de dependencias/build | lockfile revisado, escaneo de dependencias, CI protegida, artefactos firmados antes de distribución |
| Operador con privilegios excesivos | roles acotados, acceso temporal, aprobación dual para cambios críticos y auditoría |

## Controles mínimos antes de datos reales

1. Identidad de usuario verificada; autorización en servidor en todas las rutas.
2. Pruebas de aislamiento y revisión de seguridad sin hallazgos críticos abiertos.
3. TLS en tránsito, secretos protegidos y almacenamiento cifrado con acceso mínimo.
4. OAuth consentido y scopes revisados; Drive limitado a `drive.metadata.readonly` y herramientas de escritura ausentes.
5. Segmentación de corpus personal/institucional y citas verificadas.
6. Política de retención/eliminación, backup y respuesta a incidentes probada.
7. Revisión de privacidad/legal, contrato/DPA y tratamiento por Google/Bedrock.
8. Registro de eventos de seguridad sin contenido sensible por defecto.

## Gestión de vulnerabilidades e incidentes

- Mantener inventario de activos, dependencias, datos y responsables.
- Recibir reportes de seguridad por un canal definido por el patrocinador antes del piloto.
- Contener exposición: revocar tokens, bloquear conexión, preservar evidencia mínima y notificar responsables conforme al procedimiento aprobado.
- Evaluar alcance, tenants afectados, datos expuestos y obligaciones de notificación con el área legal.
- Documentar causa, acciones, lecciones y seguimiento; no borrar evidencia ni publicar detalles que faciliten abuso.

## Operación

Revisar permisos y cuentas periódicamente; separar ambientes y datos; revisar cambios de modelos, scopes, proveedores y corpus. Quien tenga acceso operativo no recibe permiso general de lectura de datos estudiantiles. Véase [privacidad](privacy.md), [control de acceso](access-control.md) y [deployment](../desarrollo/deployment.md).
