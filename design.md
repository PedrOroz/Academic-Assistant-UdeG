# Design Spec — UX/UI Desktop (PySide6, Windows)

## 1. Principios UX

| Principio | Aplicación en la interfaz | Decisión de diseño |
|---|---|---|
| Visibilidad del estado del sistema | El usuario siempre sabe si el asistente está pensando, si una fuente está conectada o si hubo error. | Barra de estado global + badges por fuente + spinner/indicador “Generando respuesta…” + timestamps de última verificación. |
| Coincidencia con el mundo real | Lenguaje académico familiar para estudiantes UDG. | Etiquetas: “Correos”, “Archivos”, “Cursos y tareas”, “Información institucional”; evitar jerga técnica. |
| Control y libertad del usuario | El usuario puede cancelar/volver, iniciar nueva conversación y cambiar tema. | Botón “Nueva conversación”, navegación libre, confirmación antes de acciones con efecto externo. |
| Consistencia y estándares | Mismos patrones en todas las pantallas. | Sistema de componentes reutilizables (botones, cards, badges, inputs, listas). |
| Prevención de errores | Evitar acciones inválidas o riesgosas. | Deshabilitar “Enviar” vacío; confirmar subida a Drive; no mostrar acciones de escritura no soportadas. |
| Reconocimiento antes que recuerdo | Opciones visibles, no comandos ocultos. | Menú lateral persistente, accesos rápidos en dashboard, chips de fuentes sugeridas. |
| Flexibilidad y eficiencia | Útil para nuevo y recurrente. | Accesos rápidos + historial de sesión + reintentar consulta. |
| Estética y diseño minimalista | Solo información relevante. | Dashboard con pocas tarjetas; chat centrado; detalles técnicos en panel secundario colapsable. |
| Ayuda ante errores | Errores claros y recuperables. | Mensajes con causa probable + acción recomendada (reintentar, revisar conexión, abrir configuración). |
| Ley de Hick | Menos opciones = decisión más rápida. | Menú lateral de 5 ítems máximo. |
| Ley de Fitts | Controles frecuentes grandes y cercanos. | Botón principal “Enviar” y “Nueva consulta” de tamaño grande, cerca del área de acción. |
| Gestalt (proximidad/similitud) | Elementos relacionados se perciben como grupo. | Cada fuente en una card con icono, nombre, estado y acción; mismo estilo para todas las cards. |

## 2. Arquitectura de información

### Mapa de navegación
```text
App (ventana única)
├── Inicio (Dashboard)
├── Asistente
│   ├── Conversación actual (sesión)
│   └── Nueva conversación
├── Fuentes
│   ├── Gmail
│   ├── Google Drive
│   ├── Google Classroom
│   └── Institucional (RAG) [Próximamente]
├── Configuración
│   ├── Perfil
│   ├── Apariencia
│   ├── Conexiones
│   └── Privacidad
└── Barra de estado (persistente)
```

### Jerarquía
- **Nivel 1 (primario):** navegación lateral.
- **Nivel 2:** contenido del módulo seleccionado.
- **Nivel 3:** paneles de detalle/acciones contextuales (drawer o panel derecho colapsable).

## 3. Sistema de navegación

- **Patrón:** ventana única con sidebar izquierdo fijo (icono + etiqueta), área de contenido central y barra de estado inferior.
- **Selección activa:** resaltado claro (fondo/acento + indicador lateral).
- **Atajos (deseable):** `Ctrl+N` nueva conversación, `Ctrl+Enter` enviar, `Ctrl+,` configuración.
- **Comportamiento:** cambiar de módulo no pierde la conversación en memoria de la sesión.
- **Módulo futuro:** “Institucional (RAG)” visible pero deshabilitado con badge “Próximamente”.

## 4. Diseño visual

### 4.1 Identidad
- Tono: académico, confiable, moderno, sobrio.
- Evitar: estética de chat genérico, gradientes excesivos, ilustraciones infantiles.

### 4.2 Paleta de colores (tokens)

| Token | Claro | Oscuro | Uso |
|---|---|---|---|
| `bg.app` | `#F6F7FB` | `#111827` | Fondo app |
| `bg.surface` | `#FFFFFF` | `#1F2937` | Tarjetas/paneles |
| `bg.sidebar` | `#EEF2FF` | `#0F172A` | Sidebar |
| `text.primary` | `#111827` | `#F9FAFB` | Texto principal |
| `text.secondary` | `#4B5563` | `#D1D5DB` | Texto secundario |
| `primary` | `#1E3A8A` | `#60A5FA` | Acciones principales |
| `primary.hover` | `#1D4ED8` | `#93C5FD` | Hover |
| `success` | `#059669` | `#34D399` | Conectado/ok |
| `warning` | `#D97706` | `#FBBF24` | Advertencia |
| `danger` | `#DC2626` | `#F87171` | Error |
| `border` | `#E5E7EB` | `#374151` | Bordes |
| `focus` | `#2563EB` | `#93C5FD` | Foco teclado |

### 4.3 Tipografía
- Familia principal: `Segoe UI` (Windows), fallback `Inter`, `Arial`, sans-serif.
- Tamaños: H1 24px semibold; H2 20px semibold; H3 16px semibold; Body 14/16px regular; Caption 12px.
- Altura de línea: 1.4–1.6 para lectura cómoda.

### 4.4 Espaciado y layout
- Grid base: 8px.
- Padding de pantalla: 24px.
- Radio: 8px (controles), 12px (cards).
- Bordes: 1px sólidos `border`.
- Máximo ancho de columna de chat: 900–1000px para legibilidad.

### 4.5 Iconografía
- Iconos de línea simples y consistentes (un set único).
- Significado fijo: Gmail (sobre), Drive (carpeta/archivo), Classroom (birrete/pizarrón), Institucional (edificio/libro), Configuración (engranaje).

### 4.6 Componentes visuales
- **Botón primario:** fondo `primary`, texto blanco, radio 8px, estado hover/disabled/loading.
- **Botón secundario:** borde `border`, fondo surface.
- **Input de chat:** multilinea, placeholder claro, contador opcional no intrusivo, botón enviar.
- **Cards de fuente:** icono, nombre, descripción, badge de estado, última verificación, acción.
- **Burbujas de chat:** usuario (alineado derecha, tono primario suave), asistente (izquierda, surface).
- **Badge de fuente:** `Gmail` / `Drive` / `Classroom` / `Institucional` / `Herramienta`.
- **Banners de estado:** info/warning/error con icono y acción.

## 5. Descripción detallada de cada pantalla

### 5.1 Inicio (Dashboard)
- **Header:** “Hola, <nombre>” + fecha corta + estado general.
- **Bloque 1 (Acceso rápido):** botón principal “Nueva consulta al asistente”.
- **Bloque 2 (Fuentes):** 4 cards (Gmail, Drive, Classroom, Institucional/RAG). Cada una con estado y acción.
- **Bloque 3 (Actividad reciente de sesión):** últimas 5 consultas (solo memoria).
- **Bloque 4 (Aviso de privacidad):** texto breve “Tus datos se consultan solo cuando lo pides”.

### 5.2 Asistente conversacional
- **Layout:** panel central de mensajes + panel lateral opcional “Contexto de consulta”.
- **Header:** título de conversación + botón “Nueva conversación”.
- **Área de mensajes:**
  - Mensaje usuario.
  - Mensaje asistente con etiqueta de categoría: Personal / Académica / Institucional.
  - Subetiqueta técnica discreta: fuente/herramienta (ej. “Fuente: Classroom · listar_tareas_classroom”).
  - Estado “Pensando…” con animación sutil.
- **Compositor:** campo multilinea, botón enviar, hint “Pregunta sobre correos, archivos o Classroom…”.
- **Panel de contexto (colapsable):** muestra qué fuentes están disponibles; permite filtrar intención (opcional MVP: solo informativo).

### 5.3 Explorador de fuentes
- Lista vertical de cards por fuente.
- **Gmail:** estado, cuenta conectada, acción “Probar conexión”, “Buscar correos recientes”.
- **Drive:** estado, nota `drive.file` (solo archivos autorizados por la app), acciones buscar/leer/subir.
- **Classroom:** estado, acción ver cursos/tareas/anuncios.
- **Institucional (RAG):** card deshabilitada, “Próximamente”, descripción de lo que incluirá.

### 5.4 Configuración y perfil
- **Perfil:** nombre para saludo (campo local).
- **Apariencia:** selector Claro / Oscuro / Sistema.
- **Conexiones:** botón “Conectar/Reautorizar Google (navegador)”, estado del token, scopes concedidos (solo lectura).
- **Privacidad:** explicación de datos locales (`.secrets/token.json`, configuración), aviso de no almacenamiento de contraseñas, confirmación antes de acciones de escritura.
- **Acerca de:** versión app, modelo configurado (solo nombre), entorno.

## 6. Estados de interfaz

| Estado | Cuándo ocurre | UI esperada |
|---|---|---|
| Inicial | Primera apertura / sin consultas | Dashboard con cards en “Sin verificar” y CTA “Nueva consulta”. |
| Carga | Llamada a Bedrock/MCP en curso | Spinner, botón enviar deshabilitado, mensaje “Consultando…” |
| Vacío | Sin resultados (correos/tareas/archivos) | Ilustración sobria + texto “No se encontraron resultados” + sugerencia. |
| Éxito | Respuesta o datos recibidos | Contenido + badge de fuente + timestamp. |
| Error | Falla API/MCP/red | Banner rojo, mensaje humano, botón “Reintentar”. |
| Sin conexión | No hay red | Banner warning, deshabilitar consultas externas, permitir navegar UI. |
| Permisos insuficientes | OAuth incompleto/403 | Banner + CTA “Reautorizar Google”. |
| Fuente no disponible | RAG no implementado / servicio caído | Card gris “No disponible/Próximamente”. |
| Sesión expirada | Token Google expirado/revocado | Mensaje + acción “Volver a conectar”. |

## 7. Flujos de interacción

### Flujo 1 — Inicio de la aplicación
1. Usuario abre app. 2. Se carga configuración local (tema, nombre). 3. Se muestra dashboard. 4. Se verifica estado de fuentes en segundo plano. 5. UI actualiza badges.

### Flujo 2 — Acceso al dashboard
1. Usuario selecciona “Inicio”. 2. Ve cards de fuentes y accesos rápidos. 3. Elige acción (chat/correos/archivos/cursos).

### Flujo 3 — Inicio de conversación
1. Usuario abre “Asistente”. 2. Escribe pregunta. 3. UI bloquea envío y muestra “Generando respuesta”. 4. Backend responde. 5. UI muestra respuesta con etiqueta de fuente.

### Flujo 4 — Consulta de Google Drive
1. Usuario pregunta por archivos o usa Explorador > Drive. 2. Sistema ejecuta `buscar_archivos_drive`. 3. Muestra resultados (nombre, dueño, fecha, enlace). 4. Si abre detalle, ejecuta `leer_archivo_drive`.

### Flujo 5 — Consulta de Gmail
1. Usuario pide correos. 2. Sistema ejecuta `buscar_correos` (filtro `@udg.mx` aplicado por backend). 3. Lista remitente/asunto/fecha. 4. Al seleccionar, `leer_correo` (solo UDG).

### Flujo 6 — Consulta de Classroom
1. Usuario pide cursos/tareas/anuncios. 2. Sistema ejecuta herramienta Classroom correspondiente. 3. Muestra tarjetas con curso, fecha, enlace.

### Flujo 7 — Consulta institucional (futura RAG)
1. Usuario entra a “Institucional”. 2. Ve estado “Próximamente”. 3. Se explica qué podrá consultar cuando RAG esté activo. 4. No se genera respuesta inventada.

### Flujo 8 — Gestión de conexiones
1. Usuario abre Configuración > Conexiones. 2. Pulsa “Conectar/Reautorizar Google”. 3. Se abre navegador externo con OAuth. 4. Al volver, app muestra resultado (éxito/error).

### Flujo 9 — Manejo de error durante consulta
1. Falla Bedrock/MCP/Google. 2. UI muestra mensaje claro. 3. Ofrece “Reintentar” y “Ver detalles técnicos” (colapsado). 4. No pierde el mensaje del usuario.

## 8. Consideraciones de accesibilidad
- Contraste mínimo WCAG AA en texto y controles.
- Tamaño de fuente base 14–16px; permitir escalar (al menos 125%).
- Navegación completa por teclado (Tab/Shift+Tab, Enter, Escape).
- Foco visible en todos los controles interactivos.
- No usar color como único indicador de estado (icono + texto).
- Etiquetas accesibles para iconos/botones.
- Mensajes de error asociados al contexto de la acción.

## 9. Justificación de decisiones de diseño
- **Desktop + sidebar:** patrón familiar en apps Windows, reduce carga cognitiva.
- **Chat + módulos:** conserva el valor conversacional pero da estructura y confianza.
- **Fuente visible:** evita que el estudiante asuma que todo es “verdad oficial”.
- **RAG visible pero deshabilitado:** comunica roadmap sin engañar.
- **Memoria de sesión:** cumple decisión del producto y reduce riesgo de privacidad.
- **Tema seleccionable:** comodidad visual en uso prolongado.
- **Navegador externo OAuth:** reutiliza flujo existente, reduce complejidad y riesgo de seguridad.