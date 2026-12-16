# Resumen ejecutivo — Academic Assistant

> **Estado del documento:** síntesis de la visión futura y del prototipo local. Academic Assistant es un nombre provisional; no implica patrocinio ni aval de la Universidad de Guadalajara (UDG).

## 1. Problema

La información académica está repartida entre correo, Classroom, Drive y avisos institucionales. El estudiante puede perder fechas o contexto si tiene que revisar cada canal manualmente. El repositorio expresa este problema, pero todavía no demuestra que exista un servicio integrado ni mide su impacto; validarlo con estudiantes es parte de la Fase 0.

## 2. Usuarios y valor

El producto futuro se orienta a estudiantes UDG. La primera ronda de feedback técnico se limita a representantes y estudiantes de Ciencias Computacionales, usando la app offline y documentos mock; no se conectan cuentas ni datos reales. Otras carreras solo se consideran después de aplicar ese feedback y obtener las autorizaciones aplicables. Coordinadores, docentes y administradores son roles futuros, no usuarios con acceso habilitado.

## 3. Propuesta de producto

El prototipo actual es una app desktop PySide6 que recupera localmente texto de documentos Markdown de ejemplo y cita archivo/sección. La visión futura contempla fuentes autorizadas y un corpus institucional curado, con consentimiento, citas y separación de datos. No reemplaza plataformas universitarias ni emite decisiones oficiales.

## 4. Alcance del primer producto

El piloto técnico actual incluye Chat, Fuentes, Conexiones y Organizador; solo el chat local mock y las tareas sintéticas están disponibles. No inicia OAuth ni llamadas AWS/Google, no consulta fuentes oficiales y no usa PII. No incluye escrituras, inscripción, trámites críticos, decisiones académicas ni recordatorios autónomos. Una cohorte más amplia o datos reales requieren primero corregir según feedback y completar autorizaciones.

## 5. Situación técnica comprobada

El repositorio incluye app PySide6 offline, retrieval léxico local de `docs/mock_oficial/` con cita de archivo/sección, aviso no oficial persistente y organizador sintético. Las pruebas verifican retrieval/abstención y vistas principales. La app no usa Bedrock, MCP, OAuth ni red. Existe un loop CLI con Bedrock Converse/MCP y OAuth de Google en herramientas separadas; Gmail/Drive filtran dominios exactos `udg.mx` y `alumnos.udg.mx`; Drive solo metadatos con `drive.metadata.readonly`, sin herramientas de escritura. Tokens previos con `drive.file` requieren reautorización. `gmail_read.py` sigue siendo stub. No hay API FastAPI, persistencia, RAG vectorial, Docker ni CI/CD. El historial desktop solo vive en memoria.

## 6. Arquitectura propuesta

Mantener el prototipo desktop en ejecución local. Si un piloto autorizado necesita servicio compartido, evaluar un monolito modular Python con API y autorización de servidor antes de añadir PostgreSQL, almacenamiento de objetos o multi-tenancy. Evaluar Bedrock Knowledge Bases frente a PostgreSQL/pgvector solo cuando haya corpus aprobado y necesidades claras; no desplegar cloud sin aprobación de privacidad, costos y operación. Véase [arquitectura](arquitectura/system-architecture.md) y [decisión RAG](adr/ADR-003-rag.md).

## 7. Riesgos y decisiones pendientes

La brecha anterior de `drive.file` y `subir_archivo_drive` se cerró: el scope actual es `drive.metadata.readonly` y el servidor solo expone herramientas de lectura. Los dominios permitidos se comparan exactamente como `udg.mx` y `alumnos.udg.mx`; no acreditan identidad institucional. Los datos personales/educativos requieren revisión institucional/legal, retención, consentimiento, aprobación OAuth y evaluación del tratamiento de Bedrock antes de pruebas reales. Los mocks no son fuentes oficiales. No se debe inferir disponibilidad de APIs UDG o LEO.

## 8. Plan de avance

El roadmap ordena seis etapas (Fase 0–5): descubrimiento y gobernanza; prototipo desktop local con feedback inicial de Ciencias Computacionales; considerar cohortes posteriores solo tras corregir y obtener autorizaciones; refinar escritorio y corpus gobernado; evaluar operación institucional; y decidir escalamiento o cierre según evidencia. Cada fase incluye dependencias, riesgos y criterio de salida en [product-roadmap.md](producto/product-roadmap.md).

## Documentación de apoyo

- [Visión y problema](producto/vision.md) · [usuarios](producto/target-users.md)
- [Alcance MVP](mvp/mvp-scope.md) · [requisitos](mvp/requirements.md) · [piloto](mvp/pilot-plan.md)
- [Seguridad](seguridad/security-policy.md) · [privacidad](seguridad/privacy.md)
- [Guía de desarrollo](desarrollo/development-guide.md) · [ADRs](adr/ADR-001-backend.md)

**Decisión ejecutiva solicitada:** mantener la primera ronda limitada a feedback técnico local de representantes y estudiantes de Ciencias Computacionales. No autoriza acceso a cuentas/datos reales ni operación institucional; ampliar a otras carreras requiere incorporar feedback y completar las autorizaciones aplicables.
