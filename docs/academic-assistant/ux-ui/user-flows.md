# Flujos de usuario

El flujo de consulta offline está implementado en la app PySide6. Las conexiones y otros flujos describen fases futuras y no están habilitados en la demo.

## 1. Primera consulta con datos de demostración

```mermaid
flowchart TD
    A[Abrir app PySide6] --> B[Ver aviso persistente demo/no oficial]
    B --> C[Escribir consulta en español]
    C --> D[Recuperar secciones mock localmente]
    D --> E[Respuesta con archivo y sección]
    D --> F[Sin coincidencias: abstención]
```

El usuario puede consultar sin conectar Google o AWS. La demo no abre ni procesa el enlace externo del documento; muestra referencia al archivo y a la sección local.

## 2. Conexión Google (no disponible en el piloto técnico)

1. Abrir **Conexiones** y elegir Google.
2. Leer finalidad, datos consultados, scopes y límites; indicar que Drive solo consulta metadatos con `drive.metadata.readonly`.
3. Aceptar o cancelar; cancelar vuelve al asistente sin degradar a consentimiento implícito.
4. Completar flujo OAuth en navegador externo.
5. Validar identidad/scopes en servidor; si hay scope extra o faltante (incluido un token antiguo con `drive.file`), no activar herramientas y pedir una nueva autorización.
6. Mostrar servicios habilitados y fecha; el usuario puede desconectar o revocar en Google.

## 3. Consulta con evidencia (flujo futuro para fuentes autorizadas)

1. Escribir pregunta.
2. Mostrar qué fuentes autorizadas se consultarán, si la política lo requiere.
3. Autorizar y recuperar resultados del ámbito privado o institucional correspondiente.
4. Mostrar respuesta sintética y tarjetas de cita con origen, fecha y estado.
5. Si faltan resultados, existe conflicto o el documento expiró, mostrar abstención/advertencia y no inventar.
6. El estudiante abre la fuente original para confirmar.

## 4. Revocación y eliminación (no disponible en la demo)

```mermaid
flowchart LR
    A[Configuración] --> B[Desconectar proveedor]
    B --> C[Revocar token en servidor]
    C --> D[Confirmar bloqueo de llamadas]
    D --> E[Solicitar borrado de datos retenidos]
    E --> F[Eliminar índices y cache]
    F --> G[Confirmar resultado o excepción]
```

Si la revocación del proveedor requiere acción externa, mostrar instrucciones y mantener bloqueado el acceso desde la aplicación. La eliminación identifica qué datos ya no están disponibles y qué copia legal/operativa permanece, con razón y plazo.

## 5. Reportar fuente

Desde cita → seleccionar “Reportar fuente” → elegir fecha incorrecta/rota/irrelevante → agregar comentario opcional → previsualizar datos a enviar → confirmar. Por defecto enviar identificador de fuente y fragmento mínimo, no historial completo ni contenido de correo.

## 6. Errores

- **OAuth cancelado:** volver a estado desconectado.
- **Permiso insuficiente:** mostrar scope faltante; no simular conexión.
- **Proveedor/modelo no disponible:** conservar consulta local solo si el usuario lo decide; no enviar a proveedor alterno sin aviso.
- **Sin fuente vigente:** abstenerse y sugerir consultar canal oficial aprobado, sin inventar URL.

Véase [criterios de aceptación](../mvp/acceptance-criteria.md), [privacidad](../seguridad/privacy.md) y [requisitos de integración](../arquitectura/integrations.md).
