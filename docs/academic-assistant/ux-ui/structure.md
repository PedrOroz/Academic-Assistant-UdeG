# Estructura de información

## Navegación implementada

```text
Ventana PySide6
├── Chat (consulta offline y respuesta citada)
├── Fuentes (documentos/secciones mock)
├── Conexiones (Google y AWS no conectados)
└── Organizador (tareas sintéticas)
```

El historial se conserva únicamente en memoria de la ventana. No existe una sección de privacidad, consentimiento OAuth ni persistencia en esta demo.

## Reglas de navegación

- La franja superior identifica permanentemente modo demo/fuente no oficial y pide no ingresar datos personales.
- Fuentes muestra nombres de archivo y secciones mock disponibles.
- La vista Conexiones informa que los proveedores están desconectados y que no inicia OAuth.
- Organizador etiqueta tareas como sintéticas y fechas como ficticias.
- Las respuestas citan archivo y sección; una consulta sin coincidencias presenta abstención.

## Componentes y estados

| Componente | Estados principales |
|---|---|
| Chat | vacío, escribiendo, respuesta citada, abstención, timeout, error |
| Conexión Google | no conectada, consentimiento pendiente, conectada, scope incompleto, expirada, revocada |
| Fuente | aprobada vigente, vencida, retirada, personal, mock/no oficial, no disponible |
| Borrado | no solicitado, en proceso, completado, parcial con explicación |
| Reporte | enviado, recibido, resuelto, requiere aclaración |

## Adaptabilidad

La ventana desktop es redimensionable y usa controles Qt. Accesibilidad con teclado/lector de pantalla y pruebas en Windows requieren evaluación adicional. No se abren enlaces externos desde la demo.

Véase [design.md](design.md) y [flujos](user-flows.md).
