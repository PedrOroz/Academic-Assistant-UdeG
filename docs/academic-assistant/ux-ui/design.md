# Principios de diseño UX/UI

## Estado

El prototipo incluye una interfaz local PySide6 para el piloto técnico: Chat, Fuentes, Conexiones y Organizador. No es una interfaz institucional ni abre OAuth o servicios externos. La barra persistente identifica “MODO DEMO · FUENTE NO OFICIAL”, pide no ingresar datos personales y deja claro que Google/AWS están desconectados.

## Principios

- **Respuesta verificable:** mostrar texto, fuente, fecha/versión y tipo de fuente con jerarquía clara.
- **Privacidad visible:** ninguna conexión se realiza sin consentimiento comprensible; explicar scopes, estado, desconexión y eliminación.
- **Incertidumbre honesta:** diferenciar “sin datos”, “error de conexión”, “sin permiso”, “fuente vencida” y “no puedo verificar”.
- **Control del estudiante:** selección de conexión y ámbito por consulta; ninguna acción de escritura oculta.
- **No oficial por defecto:** identidad visual y textos no deben sugerir aval UDG/LEO sin aprobación.
- **Accesibilidad:** navegación por teclado, orden lógico de foco, etiquetas semánticas, contraste, zoom y contenido legible.
- **Carga cognitiva baja:** respuestas breves, fechas explícitas, detalles bajo demanda, sin presentar score de similitud como probabilidad.

## Componentes implementados en el prototipo

- Chat local de consulta con citas por archivo y sección; se abstiene si no encuentra coincidencias.
- Vista Fuentes que lista los archivos y secciones mock.
- Vista Conexiones que muestra Google y AWS como no conectados e indica que OAuth no está habilitado.
- Organizador con tareas sintéticas y fechas ficticias, sin conexión con Classroom ni recordatorios.

## Componentes propuestos para fases posteriores

- Tarjetas de fuente institucional aprobada o fuente personal con permisos, fecha y versión.
- Centro de conexiones con scopes, última actualización, consentimiento y desconexión.
- Panel de privacidad/retención y reporte de errores de fuente.

## Lenguaje

Usar español sencillo. La demo debe decir “mock/no oficial” en cada respuesta y fuente; no puede sugerir que consultó a UDG, Google o AWS. “Fuente oficial validada” solo cuando un documento fue aprobado y está vigente; “conectado” no significa que todas las cuentas o recursos estén disponibles.

## Evaluación

Probar con estudiantes: comprensión de consentimiento, identificación de citas y mocks, recuperación de error y revocación. Accesibilidad con teclado/lector de pantalla y lenguaje inclusivo se evalúa antes del piloto. Véase [structure.md](structure.md), [flujos](user-flows.md) y [plan piloto](../mvp/pilot-plan.md).
