# Privacidad y gobernanza de datos

## Estado

Documento de diseño sujeto a revisión institucional/legal. No constituye aviso de privacidad, evaluación de impacto, consentimiento válido ni acuerdo con proveedores. No se debe procesar datos reales de estudiantes hasta que las áreas responsables aprueben finalidades, base jurídica, transferencias, retención y derechos. La app del feedback técnico usa archivos mock locales, no conecta Google/AWS y muestra una advertencia para no ingresar datos personales.

## Datos y finalidades posibles

| Categoría | Ejemplos | Finalidad limitada propuesta |
|---|---|---|
| Identidad mínima | identificador estable, dominio/estado de cuenta | autenticar y autorizar |
| Datos educativos | cursos, tareas, avisos y entregas propias | responder consultas específicas |
| Comunicación | metadatos o contenido de correo | solo buscar/consultar bajo solicitud y alcance consentido |
| Documentos | archivo personal o institucional | recuperar evidencia con autorización y control de vigencia |
| Conversación | pregunta y respuesta | memoria temporal de sesión; persistencia requiere decisión explícita |
| Operación | error, latencia, costo, evento de acceso | seguridad y calidad minimizando contenido |

Los datos pueden revelar desempeño, relaciones, horarios o circunstancias personales. No recolectar datos especiales ni inferir atributos sensibles como objetivo del producto.

## Minimización y propósito

- Recuperar solo lo necesario para la pregunta actual; no sincronizar buzones/Drive completos por defecto.
- No entrenar modelos con datos del estudiante ni reutilizar contenido entre usuarios.
- No enviar cuerpo completo de documentos/correos a Bedrock cuando basten fragmentos.
- No registrar prompts, cuerpo de correo, OAuth token ni resultados completos en logs.
- Separar corpus personal, institucional y mock.

## Terceros y transferencias

Google APIs y Amazon Bedrock son proveedores externos. Antes del piloto, confirmar permisos OAuth y verificación de aplicación, región, tratamiento y retención de datos, subprocesadores, términos, DPA/contrato, transferencias y mecanismos de eliminación. “No entrenar con datos” no significa “no procesar/retener”; validar el servicio y configuración concretos. Almacenamiento AWS (PostgreSQL/S3) también requiere región, cifrado, acceso y retención aprobados.

## Retención y derechos

Definir antes de piloto una tabla aprobada para cada categoría: propósito, periodo, ubicación, quién accede, borrado, backup y excepción legal. Valores concretos están pendientes de revisión; el diseño debe permitir expiración breve, revocación, exportación/borrado cuando corresponda y eliminación de índices/cachés. La persistencia del historial está fuera por defecto: hoy el prototipo solo conserva memoria en sesión.

## Consentimiento y transparencia

Separar consentimiento de conexión OAuth, participación en piloto y persistencia de conversación. Informar finalidad, datos consultados, proveedor, scopes, opciones, límites, riesgos y cómo revocar. La conexión Google actual no acredita aprobación institucional. Drive usa `drive.metadata.readonly` y no ofrece lectura de contenido ni escritura. Tokens previos con `drive.file` se rechazan y deben volver a autorizarse; el proceso no los revoca.

## Gobernanza

Nombrar responsable de producto, custodio de corpus, responsable de privacidad y soporte. Documentos oficiales necesitan fuente, permiso/licencia, versión, vigencia, aprobador y vía de corrección. La UDG/LEO no ha confirmado API ni convenio en la evidencia revisada.

Véase [plan de piloto](../mvp/pilot-plan.md), [integraciones](../arquitectura/integrations.md) y [política de seguridad](security-policy.md).
