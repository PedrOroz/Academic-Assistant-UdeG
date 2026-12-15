# Tasks — Implementación de interfaz de escritorio (PySide6)

## 1. Estrategia de entrega

- **Producto:** app de escritorio Windows (PySide6).
- **Regla:** no mezclar funcionalidades actuales con futuras; RAG se muestra como planificado.
- **Base existente a reutilizar:** `bedrock_client.py`, `mcp_client.py`, `gmail_mcp_server.py`, `gmail_auth.py`, `persona.py`.

## 2. Priorización

| Prioridad | Incluye | Resultado |
|---|---|---|
| P0 (MVP) | Shell desktop, Dashboard, Chat, integración Bedrock/MCP, estados de error, tema | App usable para consultas reales |
| P1 | Explorador de fuentes completo, configuración/perfil, confirmación de subida Drive | Experiencia completa y confiable |
| P2 | Pulido visual/accesibilidad, empaquetado Windows, QA | Entregable instalable |
| P3 (Futuro) | RAG institucional, metadatos de citas, historial persistente | Evolución a asistente institucional |

## 3. Hitos y tareas

### Hito 0 — Preparación técnica (P0)
**Dependencias:** ninguna.

- [ ] T0.1 Validar compatibilidad PySide6 con Python 3.14 en Windows; definir versión de Python para build.
  - Criterio: rueda/instalación PySide6 confirmada en entorno Windows objetivo.
- [ ] T0.2 Agregar dependencias de UI/empaquetado (`PySide6`, `pyinstaller`) en estrategia acordada.
  - Criterio: entorno de desarrollo puede ejecutar una ventana PySide6 vacía.
- [ ] T0.3 Definir punto de entrada GUI (`python -m src.app.app` propuesto).
  - Criterio: comando de arranque documentado.

### Hito 1 — Shell de aplicación (P0)
**Dependencias:** Hito 0.

- [ ] T1.1 Crear `MainWindow` con sidebar + `QStackedWidget` + status bar.
  - Criterio: navegación entre 5 módulos sin cerrar la app.
- [ ] T1.2 Implementar sistema de tema (Claro/Oscuro/Sistema) con tokens/QSS.
  - Criterio: cambio de tema en sesión y aplicado a toda la UI.
- [ ] T1.3 Crear `AppState` en memoria (conversación, estado de fuentes, tema).
  - Criterio: estado compartido entre vistas.

### Hito 2 — Dashboard (P0)
**Dependencias:** Hito 1.

- [ ] T2.1 Implementar Dashboard con saludo, CTA “Nueva consulta”, cards de fuentes.
  - Criterio: se muestran Gmail, Drive, Classroom y RAG (planificado).
- [ ] T2.2 Implementar verificación de estado de fuentes (Google token/scopes, MCP disponible).
  - Criterio: cada card muestra estado real o “Sin verificar” con acción.
- [ ] T2.3 Mostrar consultas recientes de sesión.
  - Criterio: lista se actualiza al enviar mensajes en chat.

### Hito 3 — Asistente conversacional (P0)
**Dependencias:** Hito 1, servicios existentes.

- [ ] T3.1 Implementar ChatView (historial, composer, botón enviar, nueva conversación).
  - Criterio: UI permite enviar mensajes y ver historial en memoria.
- [ ] T3.2 Crear worker asíncrono para llamadas Bedrock/MCP (no bloquear UI).
  - Criterio: la ventana sigue respondiendo durante la consulta.
- [ ] T3.3 Integrar `BedrockClient` + `MCPToolClient` (reuso de lógica actual).
  - Criterio: consulta real devuelve respuesta en la UI.
- [ ] T3.4 Manejar estados: carga, vacío, éxito, error, reintento.
  - Criterio: errores AWS/Google se muestran con mensaje humano y acción.
- [ ] T3.5 Mostrar etiqueta de fuente/categoría.
  - Criterio: cada respuesta muestra categoría; si no hay metadato, “Fuente: no determinada”.
- [ ] T3.6 (Mejora técnica) Extender adaptador para capturar nombre de herramienta usada.
  - Criterio: UI puede mostrar “Fuente: Gmail (`buscar_correos`)” cuando aplique.

### Hito 4 — Explorador de fuentes (P1)
**Dependencias:** Hito 3.

- [ ] T4.1 Vista de fuentes con cards y acciones por fuente.
  - Criterio: Gmail/Drive/Classroom ejecutan acciones de consulta.
- [ ] T4.2 Flujo de lectura de detalle (correo/archivo) con presentación segura.
  - Criterio: contenido largo se muestra con scroll y sin romper layout.
- [ ] T4.3 Flujo de subida a Drive con `ConfirmDialog`.
  - Criterio: no se ejecuta `subir_archivo_drive` sin confirmación.
- [ ] T4.4 Estado RAG “Próximamente / No disponible”.
  - Criterio: sin llamadas reales ni respuestas simuladas institucionales.

### Hito 5 — Configuración y privacidad (P1)
**Dependencias:** Hito 1.

- [ ] T5.1 Pantalla de perfil (nombre de saludo local).
  - Criterio: nombre se refleja en dashboard.
- [ ] T5.2 Selector de tema Claro/Oscuro/Sistema.
  - Criterio: preferencia se guarda localmente (no sensible).
- [ ] T5.3 Panel de conexiones Google (estado token/scopes, reautorizar).
  - Criterio: botón abre navegador externo para OAuth; UI muestra resultado.
- [ ] T5.4 Panel de privacidad/permisos.
  - Criterio: muestra aviso de datos locales y confirmaciones requeridas.

### Hito 6 — Calidad y empaquetado (P2)
**Dependencias:** Hitos 1–5.

- [ ] T6.1 Pruebas unitarias de servicios/adaptadores (estado, mapeo de errores, parsing).
  - Criterio: tests pasan en CI/local.
- [ ] T6.2 Pruebas manuales de flujos UX (éxito/error/sin conexión/sin permisos).
  - Criterio: checklist de QA completado.
- [ ] T6.3 Accesibilidad básica (teclado, foco, contraste, labels).
  - Criterio: navegación por teclado completa en módulos MVP.
- [ ] T6.4 Empaquetado PyInstaller para Windows.
  - Criterio: ejecutable `.exe` inicia y abre dashboard en Windows 10/11.
- [ ] T6.5 Documentar instalación/ejecución/limitaciones.
  - Criterio: README o guía de release actualizada.

### Hito 7 — Futuro (P3, no MVP)
**Dependencias:** RAG backend real.

- [ ] T7.1 Integrar búsqueda institucional RAG con citas verificables.
- [ ] T7.2 Mostrar documento/sección/fecha de actualización por respuesta institucional.
- [ ] T7.3 Historial persistente local (opcional, con decisión de privacidad).
- [ ] T7.4 Acciones adicionales Google solo con permisos y confirmación.

## 4. Dependencias entre tareas

```text
T0 -> T1 -> T2
T1 -> T3 -> T4
T1 -> T5
T2,T3,T4,T5 -> T6 -> (release MVP)
T6 + backend RAG -> T7
```

## 5. Orden recomendado de desarrollo
1. T0.1–T0.3 (base técnica)
2. T1.1–T1.3 (shell + estado + tema)
3. T3.1–T3.4 (chat funcional real) — valor principal
4. T2.1–T2.3 (dashboard)
5. T3.5–T3.6 (etiquetas de fuente)
6. T4.1–T4.4 (explorador)
7. T5.1–T5.4 (configuración)
8. T6.1–T6.5 (calidad + empaquetado)

## 6. Criterios de finalización

### Definición de Hecho (DoD) por tarea
- Funciona en Windows objetivo.
- Sin bloqueo de UI en operaciones remotas.
- Maneja estado de error/éxito/vacío.
- No expone secretos.
- Respeta alcance (sin features futuras simuladas).

### Definición de Hecho (MVP)
- El estudiante abre la app, ve dashboard y estado de fuentes.
- Puede chatear con el asistente y recibir respuesta de Bedrock.
- Puede consultar correos UDG, archivos Drive y cursos/tareas/anuncios Classroom.
- La UI muestra categoría/fuente de la respuesta (o “no determinada” cuando no hay evidencia).
- RAG aparece como “Próximamente”.
- Tema seleccionable funciona.
- Existe ejecutable empaquetado para Windows.

## 7. Riesgos y mitigaciones

| Riesgo | Impacto | Mitigación |
|---|---|---|
| PySide6 no disponible para Python 3.14 en Windows | Bloquea build | Validar en T0.1; usar Python 3.12/3.13 para empaquetado |
| Backend no entrega metadatos de fuente | Etiquetado limitado | T3.6 adaptador; degradar a “no determinada” |
| OAuth token expira/revoca | Fuente Google falla | Estado claro + botón reautorizar |
| Llamadas lentas a AWS/Google | UI congelada | Workers Qt + timeout + reintento |
| Confusión entre datos personales e institucionales | Pérdida de confianza | Etiquetas de categoría obligatorias + RAG deshabilitado |