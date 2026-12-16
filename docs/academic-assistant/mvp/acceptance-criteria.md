# Criterios de aceptación del MVP

Todos los casos son requisitos de salida propuestos. Los criterios de producto que no se indican como verificados siguen siendo requisitos futuros; el subconjunto local del piloto cuenta con pruebas offline.

## Cobertura verificada del piloto técnico

- `test_demo_knowledge.py`: extrae secciones mock, genera citas de archivo/sección, marca fuentes no oficiales, se abstiene sin coincidencias y excluye las secciones de fixture “Cita esperada”.
- `test_desktop_app.py`: verifica pestañas, respuesta citada, estado Google/AWS no conectado y tareas/fechas sintéticas.
- La interfaz mantiene un aviso de modo demo/no oficial y de no ingresar datos personales.
- Esta cobertura no valida precisión institucional, acceso a cuentas reales, multi-tenancy, privacidad para operación compartida ni aprobación de cohortes.

## AC-01 — Evidencia y citas (FR-02, FR-05, FR-06)

- **Dado** un documento aprobado con versión, procedencia y fragmento recuperable, **cuando** pregunto por un dato contenido ahí, **entonces** la respuesta incluye una cita que lleva al documento y a la versión/fragmento pertinente.
- **Dado** que no existe fuente autorizada, **cuando** pregunto por un hecho académico, **entonces** el asistente se abstiene de afirmarlo como hecho y comunica que no pudo verificarlo.
- **Dado** un documento mock, **cuando** aparece en respuesta, **entonces** cada vista lo marca “no oficial / ejemplo” y no lo etiqueta como política UDG.

## AC-02 — Conflicto y vigencia (FR-06, FR-11)

- Si dos documentos vigentes tienen datos incompatibles, se muestran las citas en conflicto, se evita una recomendación concluyente y se ofrece el canal oficial disponible.
- Una fuente retirada no aparece en búsquedas normales; su uso histórico queda solo en auditoría según retención.
- Una fecha se presenta tal como aparece en la fuente; no se inventa zona horaria ni vigencia.

## AC-03 — Consentimiento y scopes (FR-03, NFR-02)

- Antes de OAuth, la pantalla informa proveedor, propósito, servicios y scopes; no inicia flujo por defecto.
- Al recibir scopes no permitidos o ausentes, el sistema no habilita herramientas y muestra pasos de remediación.
- Drive usa `drive.metadata.readonly`; el alcance consulta metadatos sin descargar contenido y no ofrece herramientas de subir/editar/eliminar.
- Un token anterior con `drive.file` es rechazado con instrucción de volver a autorizar; no se intenta revocarlo.

## AC-04 — Aislamiento (FR-04, NFR-01)

- Cada operación API recibe identidad autenticada y tenant resuelto en servidor; el cliente no puede escoger un `tenant_id` ajeno.
- Casos de lectura, búsqueda, caché, logs y RAG con tenant A no devuelven registros de tenant B.
- Intentos de acceso cruzado se deniegan, generan evento auditable y no revelan si el recurso ajeno existe.
- Una revisión independiente confirma que RLS, si se usa, es defensa adicional y no el único control de autorización.

## AC-05 — Separación de corpus personal/institucional (FR-05)

- Una consulta institucional no recupera archivos personales.
- Una consulta personal no incorpora corpus de otro usuario.
- Las citas muestran claramente el tipo de fuente y la política aplicable.

## AC-06 — Desconexión y borrado (FR-08, NFR-04)

- Desconectar una cuenta impide nuevas llamadas a su proveedor desde el sistema.
- El flujo de borrado confirma identificadores de datos cubiertos, resultado y excepciones de retención.
- La repetición de la solicitud es idempotente y queda registrada sin conservar contenido innecesario.

## AC-07 — Herramientas sin escritura (FR-09)

- La lista de herramientas expuesta al modelo/API solo contiene operaciones de lectura aprobadas.
- Se verifica mediante la allowlist MCP que no se publique ninguna herramienta de escritura, incluida subida, edición o eliminación.
- Un intento de invocar acción desconocida se rechaza y registra como evento de seguridad, sin fallback que ejecute una escritura.

## AC-08 — Errores y modo de demostración (FR-01, US-08)

- Si Bedrock o Google no están disponibles, se presenta error explícito; el stub se identifica como simulación.
- La prueba de modo stub verifica que no se crean clientes de red AWS/Google.
- Las fixtures y los datos mock no se presentan como información real de estudiante o UDG.

## AC-09 — Accesibilidad y operación

- Navegación principal y diálogo de consentimiento se completan con teclado.
- Controles tienen nombre accesible y estado de conexión entendible.
- Logs de producción no registran cuerpo de correo, prompts ni token por defecto.
- Límites de tamaño, tiempo y número de resultados previenen consumo sin control.

## Evidencia requerida para aprobar

Informe de pruebas automatizadas de aislamiento, pruebas manuales de consentimiento y citas, evaluación de privacidad/security, capturas del flujo con datos sintéticos y aprobación del responsable del piloto. No se debe pilotear con datos reales si algún criterio Must falla.
