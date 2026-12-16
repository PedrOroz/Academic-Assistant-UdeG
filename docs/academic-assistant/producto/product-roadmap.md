# Roadmap de producto — Fases 0 a 5

> Las fases son una secuencia propuesta, no fechas ni compromisos. El paso a cada fase requiere criterio de salida y aprobación de sus dependencias.

## Fase 0 — Descubrimiento, gobernanza y decisión

- **Objetivo:** comprobar el problema y establecer condiciones de privacidad, legalidad, patrocinio y uso de fuentes.
- **Funcionalidades/actividades:** entrevistas; feedback técnico de representantes y estudiantes de Ciencias Computacionales sobre la demo offline; inventario de datos; mapa de riesgos; revisión de OAuth, proveedor de modelo y corpus; definición de responsables.
- **Requisitos:** consentimiento para investigación; documentación de flujos y propósito; evaluación de impacto y revisión institucional/legal.
- **Dependencias:** estudiantes/representantes participantes, responsable institucional, asesoría de privacidad y dueños de fuentes.
- **Riesgos:** necesidad no confirmada; incompatibilidad con políticas institucionales; ausencia de responsable o acceso autorizado.
- **Entregables:** hallazgos de investigación, mapa de datos, matriz de riesgos, decisión de continuar/pausar/cerrar y alcance de piloto.
- **Criterio de fin:** problema priorizado con evidencia, responsables nombrados y aprobaciones/pendientes explicitados; sin esto, no conectar datos reales.

## Fase 1 — Prototipo local controlado

- **Objetivo:** entregar un prototipo local que permita feedback técnico sin usar cuentas ni datos reales.
- **Funcionalidades:** app PySide6 con Chat, Fuentes, Conexiones y Organizador; retrieval léxico local de Markdown mock con referencias de archivo/sección; tareas sintéticas y abstención sin coincidencias.
- **Requisitos:** aviso persistente demo/no oficial, llamadas externas deshabilitadas, sin acciones de escritura, pruebas offline.
- **Dependencias:** Python y PySide6; no requiere credenciales AWS/Google.
- **Riesgos:** cobertura y relevancia limitadas del retrieval, confundir ejemplos con información oficial, compatibilidad del empaquetado desktop aún no validada.
- **Entregables:** prototipo local, pruebas de retrieval/UI y documentación de límites.
- **Criterio de fin:** pruebas offline pasan; ninguna acción de escritura está disponible; fuentes mock y tareas sintéticas están identificadas; feedback queda limitado a representantes/alumnos de Ciencias Computacionales.

## Fase 2 — MVP de lectura y piloto acotado

- **Objetivo:** después de revisar e incorporar el feedback de Ciencias Computacionales, evaluar si puede iniciarse un piloto autorizado con una cohorte posterior, potencialmente de otras carreras.
- **Funcionalidades:** API FastAPI modular, chat básico, conexión optativa de Google, consultas de lectura habilitadas, corpus oficial aprobado si ya está disponible, consentimiento y desconexión.
- **Requisitos:** autorización por servidor, tenant por usuario, separación de corpus, auditoría de acceso, minimización, supresión y métricas de calidad.
- **Dependencias:** incorporación documentada del feedback técnico; OAuth verificado/aprobado; revisión institucional/legal; responsable del corpus; entorno y soporte definidos. Sin estas condiciones, no iniciar pruebas con cuentas o datos reales.
- **Riesgos:** alcance OAuth sensible, exposición de contenido educativo, alucinación, costos de modelo y carga de soporte.
- **Entregables:** build piloto, protocolo de consentimiento, guía de soporte, evaluación de calidad y reporte de incidentes.
- **Criterio de fin:** sin cruces entre usuarios en pruebas; citas identifican documento y versión; tareas piloto completadas con métricas y decisión documentada; incidentes críticos resueltos.

## Fase 3 — Experiencia de escritorio y corpus gobernado

- **Objetivo:** refinar la app PySide6 ya implementada y gobernar fuentes para una cohorte autorizada.
- **Funcionalidades:** mejoras de accesibilidad/estabilidad, empaquetado Windows validado, vista de fuentes/conexiones conectadas solo tras autorización, importación controlada y flujo editorial de versiones/feedback.
- **Requisitos:** instalador firmado si se distribuye, actualización segura, gestión de consentimiento y política de retención.
- **Dependencias:** viabilidad de PySide6/Windows comprobada; corpus y derechos de distribución aprobados.
- **Riesgos:** costo de empaquetado, soporte multiplataforma, corpus obsoleto y crecimiento de superficie de ataque.
- **Entregables:** interfaz validada, esquema editorial, métricas de vigencia y proceso de retiro de documentos.
- **Criterio de fin:** tareas de usuario se completan accesiblemente; fuente inválida se puede retirar; no hay brechas críticas abiertas.

## Fase 4 — Evaluación de operación institucional

- **Objetivo:** determinar si existe caso aprobado para un servicio hospedado y multi-tenant.
- **Funcionalidades:** despliegue aislado, administración delimitada de universidad/centro/carrera, observabilidad, backups y gestión operativa.
- **Requisitos:** contratos, DPA/retención, revisión de Bedrock y Google, evaluación de impacto, respuesta a incidentes, RLS como defensa adicional y pruebas de aislamiento.
- **Dependencias:** propietario de servicio, presupuesto, región y arquitectura aprobadas por institución; APIs/contratos si se integran sistemas UDG/LEO.
- **Riesgos:** gasto cloud, datos cross-tenant, operación sin personal, dependencia de proveedor y cambios regulatorios.
- **Entregables:** evaluación de preparación operativa, modelo de soporte y plan de continuidad.
- **Criterio de fin:** revisión de seguridad y privacidad aceptada, recuperación ensayada, aislamiento verificado y costos aprobados; si no, mantener modo local o detener.

## Fase 5 — Escalamiento o cierre

- **Objetivo:** decidir con evidencia si ampliar, mantener limitado o cerrar el producto.
- **Funcionalidades:** solo las que muestren valor y tengan autorización; no se presupone automatización ni integración nueva.
- **Requisitos:** evaluación periódica de equidad, calidad, costos, soporte, permisos y vigencia; plan de portabilidad y borrado.
- **Dependencias:** resultados de piloto y operación; aprobación explícita para cada nueva fuente o acción.
- **Riesgos:** expansión de propósito, degradación de calidad, carga de mantenimiento y dependencia institucional.
- **Entregables:** decisión de escala/cierre, roadmap revisado, informe de resultados y disposición segura de datos.
- **Criterio de fin:** decisión aprobada por responsables, con evidencia de impacto, costo total, riesgo residual y plan de salida.

## Relación con otros documentos

El [MVP](../mvp/mvp-scope.md) define límites de producto; el [plan piloto](../mvp/pilot-plan.md) detalla evaluación; los [ADRs](../adr/ADR-001-backend.md) capturan decisiones técnicas.
