# Despliegue propuesto

## Estado actual

No se encontró Dockerfile, compose, pipeline CI/CD ni servicio FastAPI desplegado. El prototipo ejecutable incluye una app PySide6 local offline y un loop CLI independiente. Este documento define una evolución posible, no instrucciones para desplegar hoy un servicio productivo.

## Etapas

### Desarrollo local

- App PySide6 offline con documentos mock y tareas sintéticas.
- El loop CLI está separado; no habilitar OAuth/Bedrock real sin autorización.
- No solicitar ni ingresar PII en la demo.
- `.env` y `.secrets/` locales e ignorados por Git.
- Pruebas offline obligatorias.

### Piloto controlado

- Entorno separado de producción; participantes y datos aprobados.
- Imagen Docker reproducible si ya existe una API; usuario no root, base mínima, dependencias fijadas, health checks y secretos montados desde gestor.
- TLS en ingreso; base de datos privada; almacenamiento de objetos no público.
- Telemetría minimizada, cuotas por usuario, alertas de costo, backups cifrados y restauración probada.
- Procedimiento de despliegue, rollback, incidentes, revocación y borrado.

### Operación institucional (solo con aprobación)

- Propietario operativo y presupuesto aprobados.
- IAM de servicio mínimo, roles separados, rotación de secretos y auditoría.
- Revisión legal/privacidad, DPA/retención y evaluación de proveedores.
- Prueba independiente de aislamiento, pentest acordado y plan de continuidad.
- Soporte, SLA y procedimiento de retiro del producto documentados.

## Consideraciones AWS

Si se usa AWS, seleccionar y confirmar el **proyecto y su Región asignada** con los responsables antes de crear recursos. Todos los recursos regionales (Bedrock, cómputo, base de datos, S3, logs) deben residir en la Región aprobada; no desplegar en `us-east-1` solo porque `.env.example` lo indique. Revisar disponibilidad del modelo y APIs por Región, residencia de datos, permisos, costos y contratos. No diseñar Lambda@Edge, StackSets ni replicación multi-región para este proyecto.

S3 propuesto solo para objetos autorizados: bloqueo de acceso público, cifrado, políticas por prefijo con control de aplicación, versionado/lifecycle según retención y auditoría. El bucket no es una autorización por sí mismo. Bedrock requiere evaluar transmisión, registro, retención y región antes de usar datos reales.

## Puertas de producción

1. Requisitos Must del [MVP](../mvp/requirements.md) y criterios de aceptación pasan.
2. Privacidad/legal, scopes, corpus y uso de proveedor aprobados.
3. Threat model revisado; no hay hallazgos críticos; respuesta a incidentes ensayada.
4. Backup/restauración, borrado, revocación y aislamiento comprobados.
5. Costos, región, propietario y soporte aprobados.

Si una puerta no pasa, permanecer en entorno local de pruebas o detener; no degradar controles para cumplir una fecha.
