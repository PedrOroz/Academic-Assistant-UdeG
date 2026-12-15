# Product Spec — Asistente Académico UDG (Desktop)

## 1. Visión del producto
Aplicación de escritorio para Windows que funcione como un **asistente académico inteligente para estudiantes universitarios** de la Universidad de Guadalajara (UDG). La aplicación unifica en una sola experiencia la consulta conversacional de información personal/académica (Gmail, Google Drive, Google Classroom) y, en el futuro, información institucional oficial mediante un sistema RAG.

La interfaz debe priorizar la experiencia conversacional, pero no reducirse a una ventana de chat genérica: debe ofrecer navegación clara, contexto de fuentes, estados de conexión y controles de confianza.

## 2. Problema que resuelve
Los estudiantes consultan información dispersa en varias plataformas (correo, Drive, Classroom, portales institucionales). Esto genera fricción, pérdida de tiempo y dificultad para identificar dónde está la información relevante.

El producto busca que el estudiante pueda preguntar en lenguaje natural y obtener respuestas con contexto, indicando de qué fuente proviene la información, sin exponer datos sensibles ni realizar acciones externas sin confirmación.

## 3. Público objetivo
- Estudiantes universitarios de la UDG (cuentas `@alumnos.udg.mx` / dominio `@udg.mx`).
- Perfil principal: usuarios no técnicos que necesitan claridad, rapidez y confianza.
- Contexto de uso: laptop/PC con Windows, sesiones cortas o recurrentes durante el ciclo escolar.

## 4. Objetivos
- Ofrecer una interfaz de escritorio moderna, intuitiva y accesible.
- Centralizar acceso a Gmail, Drive y Classroom desde una sola app.
- Mostrar de forma explícita el origen de la información usada en cada respuesta.
- Reducir la carga cognitiva con navegación simple y estados visibles.
- Preparar la UI para integrar RAG institucional sin rediseñar la aplicación.

## 5. Alcance

### 5.1 Incluido en MVP (actual + diseño implementable)
- Ventana de escritorio (Windows) con navegación persistente.
- Dashboard con accesos rápidos y estado de fuentes.
- Módulo de asistente conversacional (chat) conectado al flujo existente Bedrock + MCP.
- Explorador de fuentes (Gmail, Drive, Classroom; RAG como planificado/no disponible).
- Pantalla de configuración/perfil (preferencias locales, estado de conexión, privacidad).
- Historial de conversación **solo en memoria de sesión**.
- Selección de tema: claro / oscuro / seguir sistema.
- Inicio de autenticación Google mediante navegador externo (flujo OAuth existente).
- Empaquetado para Windows (instalable/ejecutable).

### 5.2 Fuera de alcance (MVP)
- Sistema RAG institucional implementado (solo se diseña su hueco y estados).
- Envío de correos, borrado/modificación de archivos, publicación/entrega en Classroom.
- Persistencia de historial entre sesiones.
- Multiusuario local avanzado, sincronización en la nube del historial.
- Aplicación web o móvil.
- Integración con SIIAU (no existe API Google; requeriría integración aparte).

### 5.3 Futuro (planificado)
- RAG con documentación oficial UDG (trámites, reglamentos, becas, fechas, servicios).
- Citas con documento/sección/fecha de actualización cuando el backend las provea.
- Historial persistente local cifrado (si se aprueba).
- Acciones con escritura controlada (solo tras confirmación y permisos explícitos).

## 6. Funcionalidades

| ID | Funcionalidad | Estado actual (proyecto) | Estado en UI |
|---|---|---|---|
| F1 | Chat con modelo Bedrock (Converse) | Implementado (`src/bedrock_client.py`) | MVP |
| F2 | Búsqueda/lectura de correos UDG | Implementado vía MCP (`buscar_correos`, `leer_correo`) | MVP |
| F3 | Búsqueda/lectura de archivos Drive UDG | Implementado vía MCP (`buscar_archivos_drive`, `leer_archivo_drive`) | MVP |
| F4 | Subida de archivo a Drive (`drive.file`) | Implementado vía MCP (`subir_archivo_drive`) | MVP con confirmación explícita |
| F5 | Consulta de cursos/tareas/anuncios Classroom | Implementado vía MCP | MVP |
| F6 | Dashboard de estado y accesos | No implementado | MVP |
| F7 | Explorador de fuentes | No implementado | MVP |
| F8 | Configuración/perfil/preferencias | No implementado | MVP |
| F9 | Historial de conversación en sesión | No implementado | MVP |
| F10 | Tema claro/oscuro/sistema | No implementado | MVP |
| F11 | RAG institucional | No implementado (solo plan) | Futuro (visible como no disponible) |
| F12 | Voz | Stub rechazado (`tools/voice.py`) | Fuera de MVP |

## 7. Requisitos funcionales

### RF-01 Dashboard
- Mostrar saludo contextual (nombre configurable localmente; por defecto “Estudiante”).
- Mostrar tarjetas de fuentes: Gmail, Drive, Classroom, Institucional (RAG).
- Mostrar estado por fuente: Conectada, No configurada, Error, No disponible (RAG).
- Ofrecer accesos rápidos: “Nueva consulta”, “Ver correos recientes”, “Ver archivos”, “Ver cursos”.
- Mostrar consultas recientes de la sesión actual.

### RF-02 Asistente conversacional
- Permitir crear una conversación nueva y ver historial de la sesión.
- Enviar mensajes de texto y recibir respuestas del asistente.
- Mostrar indicador de “generando respuesta”.
- Mostrar errores de forma comprensible y acción de reintento.
- Renderizar texto, listas y enlaces.
- Mostrar etiqueta de origen por respuesta: **Personal (Gmail/Drive)**, **Académica (Classroom)**, **Institucional (RAG)**.
- Mostrar nombre de herramienta/fuente usada cuando el backend lo entregue (ej. `buscar_correos`).
- No asumir citas/metadatos que el backend no provea; reservar espacio UI para cuando existan.

### RF-03 Explorador de fuentes
- Listar fuentes disponibles y planificadas.
- Para cada fuente: descripción, tipo de datos, estado, última verificación, acciones.
- Gmail: acción “Probar conexión” / “Buscar correos”.
- Drive: “Buscar archivos” / “Leer archivo” (por selección) / “Subir archivo” (con confirmación).
- Classroom: “Ver cursos”, “Ver tareas”, “Ver anuncios”.
- RAG institucional: estado “Planificado / No disponible”.

### RF-04 Configuración y perfil
- Editar nombre para saludo (local, no sensible).
- Seleccionar tema: Claro / Oscuro / Sistema.
- Mostrar cuenta Google conectada (solo lectura, desde estado local/token).
- Botón para iniciar/repetir autenticación Google (abre navegador externo).
- Mostrar permisos concedidos (scopes) y aviso de privacidad.
- Mostrar ruta de datos locales (`.secrets/`, configuración) sin exponer secretos.

### RF-05 Información institucional (futura)
- Pantalla/sección visible en navegación pero marcada “Próximamente”.
- Diseño previsto: buscador, filtros (trámites, becas, reglamentos, fechas), resultados con fuente documental.
- Cada resultado futuro deberá mostrar: documento, sección, fecha de actualización, enlace/ubicación (cuando exista).

## 8. Requisitos no funcionales
- **Usabilidad:** lenguaje claro en español, sin jerga técnica para errores comunes.
- **Accesibilidad:** contraste suficiente, tamaño de fuente legible, navegación por teclado, foco visible.
- **Rendimiento:** UI no bloqueada durante llamadas a Bedrock/MCP (ejecución en hilo/worker).
- **Seguridad:** no mostrar tokens/credenciales; no registrar secretos en logs de UI.
- **Privacidad:** contenido de correos/archivos es dato sensible; minimizar exposición en pantalla.
- **Confiabilidad:** manejo de timeout/error de red/AWS/Google con mensajes accionables.
- **Mantenibilidad:** separación UI / servicios / adaptadores.
- **Portabilidad objetivo:** empaquetado para Windows 10/11 (x64).

## 9. Historias de usuario

- **HU-01** Como estudiante, quiero ver un dashboard al abrir la app para saber qué fuentes están conectadas.
  - Criterio: se muestran las 4 fuentes con estado visible.
- **HU-02** Como estudiante, quiero preguntar “¿qué correos de UDG tengo?” para no abrir Gmail.
  - Criterio: el asistente usa `buscar_correos` y muestra resultados con etiqueta Gmail.
- **HU-03** Como estudiante, quiero ver mis cursos y tareas de Classroom desde la app.
  - Criterio: puedo consultar cursos/tareas y ver respuesta etiquetada como Classroom.
- **HU-04** Como estudiante, quiero saber si la respuesta viene de mis datos o de información institucional.
  - Criterio: toda respuesta muestra categoría de fuente.
- **HU-05** Como estudiante, quiero que la app me avise si una fuente no está disponible.
  - Criterio: estado de error/no disponible visible y mensaje sin datos inventados.
- **HU-06** Como estudiante, quiero cambiar el tema visual para usar la app cómodamente.
  - Criterio: tema claro/oscuro/sistema aplicable en la sesión.
- **HU-07** Como estudiante, quiero que no se realicen acciones externas sin mi confirmación.
  - Criterio: subir archivo requiere confirmación explícita antes de ejecutar.

## 10. Criterios de aceptación (MVP)
- La app inicia en Windows y muestra navegación + dashboard sin errores.
- El usuario puede iniciar una conversación y recibir respuesta de Bedrock (con credenciales válidas).
- Las consultas a Gmail/Drive/Classroom funcionan usando el MCP existente y respetan `@udg.mx`.
- Cada respuesta del chat muestra una etiqueta de fuente/categoría.
- El explorador muestra estado real de conexión para fuentes Google.
- RAG aparece como “Planificado / No disponible”, sin simular respuestas institucionales.
- El cambio de tema funciona en la sesión.
- No se exponen tokens, rutas secretas sensibles innecesarias ni credenciales en la UI.
- Errores de red/permisos/expiración se muestran con mensaje y acción sugerida.

## 11. Restricciones y supuestos
- **Restricción:** solo escritorio (no web).
- **Restricción:** no modificar lógica de negocio existente más allá de adaptadores de UI.
- **Restricción:** no almacenar credenciales sensibles en la interfaz.
- **Supuesto:** el usuario tiene Python/entorno o paquete Windows instalado y credenciales AWS válidas.
- **Supuesto:** token Google OAuth existe o puede generarse con navegador externo.
- **Supuesto:** APIs Google (Gmail/Drive/Classroom) habilitadas en el proyecto GCP.
- **Limitación técnica:** el backend actual no devuelve metadatos estructurados de citas/fuentes por respuesta; la UI debe diseñar el contrato pero degradar con elegancia (mostrar herramienta usada cuando exista).
- **Limitación técnica:** `drive.file` solo accede a archivos abiertos/creados por la app o autorizados por el picker (según flujo OAuth); no es acceso total al Drive.
- **Riesgo:** compatibilidad de PySide6 con Python 3.14 en Windows; validar ruedas oficiales al empaquetar.
