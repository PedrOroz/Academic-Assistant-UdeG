# Alcance del MVP

## Objetivo

Construir un prototipo local que permita recibir feedback técnico sobre un chat académico con fuentes visibles, sin cuentas reales ni acciones en nombre del estudiante. El primer feedback se limita a representantes y estudiantes de Ciencias Computacionales; no constituye un piloto institucional.

## Incluido en el piloto técnico (M — indispensable)

- Aplicación de escritorio PySide6 con pestañas Chat, Fuentes, Conexiones y Organizador.
- Chat local en español que recupera fragmentos por coincidencia léxica de documentos Markdown de `docs/mock_oficial/`.
- Citas con archivo y sección; etiqueta persistente de modo demo/fuente no oficial y abstención si no encuentra coincidencias.
- Organizador con tareas y fechas sintéticas claramente marcadas, sin recordatorios.
- Estado de Google y AWS como no conectado; la app no inicia OAuth ni realiza llamadas de red.
- Historial solo en memoria durante la sesión, sin persistencia de consultas.
- Feedback técnico centrado en utilidad, claridad de citas, navegación y comprensión de límites.

## Fuera del piloto técnico (para fases posteriores)

- Conexiones Google, OAuth, Gmail/Classroom y Drive; aunque existe código de lectura separado, no se activa desde esta app.
- AWS Bedrock, API FastAPI, fuentes institucionales aprobadas, datos personales o corpus privado.
- Persistencia, multi-tenancy, base de datos, servicios hospedados y despliegue cloud.
- Revisión de resultados sobre información institucional real.

## Fuera de alcance (F — excluido)

- Enviar correo, publicar en Classroom, subir/editar/borrar archivos o cambiar permisos.
- Inscripciones, becas, calificaciones oficiales, trámites críticos o decisiones administrativas.
- Agentes autónomos, ejecución programada y acciones sin interacción.
- API institucional UDG/LEO no documentada o sin contrato y autorización.
- Uso de mock como autoridad o presentación de ejemplos como información real de UDG.
- Historial conversacional permanente por defecto.
- Analítica que identifique estudiantes, evaluación automatizada de rendimiento o entrenamiento con contenido privado.

## Cohorte y avance

La primera ronda de feedback técnico se limita a representantes y alumnos de Ciencias Computacionales, usando la demo offline y sin PII. Las pruebas con otras carreras solo se consideran después de incorporar y evaluar ese feedback, y de obtener las autorizaciones aplicables. No se autoriza por este alcance el acceso a cuentas reales ni una operación institucional.

Antes de cualquier cohorte posterior que use datos reales se requieren revisión institucional/legal y de privacidad; aprobación OAuth/scopes y verificación de Google; identidad, consentimiento, revocación, retención y respuesta a incidentes; y, si se usan, corpus aprobado y controles de aislamiento sin hallazgos críticos. Los tokens previos que incluyan `drive.file` se rechazan y requieren volver a autorizarse.

## Supuestos y dependencias

La allowlist del servidor Google separado compara exactamente los dominios `udg.mx` y `alumnos.udg.mx` para filtros de Gmail y propietarios de Drive; no autentica identidad ni constituye autorización institucional. La demo de escritorio no usa ese servidor. No hay API/contrato UDG o LEO confirmado. FastAPI, almacenamiento persistente, RAG vectorial y despliegue siguen siendo trabajo propuesto, aunque sus bibliotecas aparezcan en `requirements.txt`.

Véase [requisitos](requirements.md), [criterios](acceptance-criteria.md), [arquitectura](../arquitectura/system-architecture.md) y [plan piloto](pilot-plan.md).
