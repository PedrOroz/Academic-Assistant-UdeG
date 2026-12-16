# ADR-003: Recuperación aumentada con fuentes verificables

- **Estado:** propuesta de evaluación para producto futuro; retrieval léxico local de documentos mock implementado para feedback técnico, sin RAG vectorial/embeddings.
- **Fecha:** 2026-12-15.
- **Contexto:** `src/demo_knowledge.py` extrae secciones Markdown mock, ordena coincidencias léxicas y muestra archivo/sección; no crea embeddings ni usa ChromaDB. `docs/mock_oficial/` contiene ejemplos no oficiales, insuficientes para validar conocimiento institucional. El loop CLI separado devuelve texto final sin metadatos de cita estructurados.

## Decisión propuesta

Definir primero un contrato de recuperación y cita independiente del proveedor. Hacer una evaluación de opción administrada **Amazon Bedrock Knowledge Bases** frente a **PostgreSQL + pgvector** con preguntas, fuentes y métricas comunes. No indexar datos reales hasta aprobar privacidad, tratamiento, región, corpus y borrado.

El retrieval léxico actual basta para la demo limitada y evita credenciales y dependencias de servicio. ChromaDB/embeddings locales podrían servir para un experimento posterior con datos sintéticos; no adoptarlos como multi-tenant productivo sin demostrar aislamiento, eliminación y operación. La selección final de proveedor queda abierta hasta la evaluación institucional.

## Criterios de comparación

- Control de acceso por tenant, usuario y corpus; defensa en profundidad.
- Trazabilidad de versión, fragmento, página y origen.
- Calidad de recuperación en español, citas correctas, cobertura y abstención.
- Tratamiento de datos, región, residencia, retención, subprocesadores y borrado.
- Costos de ingesta, almacenamiento, consultas, embeddings y soporte.
- Complejidad para una persona: observabilidad, upgrades, backups y respuesta a incidentes.
- Facilidad para retirar/reindexar fuentes caducadas y eliminar datos personales.

## Alternativas consideradas

| Opción | Beneficios | Riesgos/costo |
|---|---|---|
| Bedrock Knowledge Bases | integración administrada con ecosistema AWS; reduce operación propia de algunas piezas | costo variable, dependencia de servicio/región, controles y retención deben validarse; no implica aprobación de datos |
| PostgreSQL + pgvector | modelo relacional y permisos junto a embeddings; control de flujo | operación/tuning; riesgo de consultas vectoriales sin filtro; evaluación y pipeline propios |
| ChromaDB local | útil para demostración local rápida | falta de evidencia de tenancy/operación; riesgo de etiquetar dependencia como funcionalidad |
| No usar RAG hasta tener corpus | evita respuestas basadas en ejemplos no autorizados | alcance más limitado; el asistente debe abstenerse para preguntas institucionales |

## Consecuencias

- Crear corpus gold y suite de evaluación con fuentes autorizadas y sintéticas.
- Separar físicamente o lógicamente corpus institucional y personal.
- Validar citas en código y mostrar fecha/versión; abstenerse si no hay evidencia.
- Tratar contenido recuperado como no confiable frente a prompt injection si se añade un modelo al flujo de recuperación.
- Costear y aprobar proveedor antes de enviar correos, tareas o documentos.

## Condiciones para cerrar la decisión

Seleccionar opción solo después de prueba reproducible, revisión de seguridad y privacidad, comprobación de región/contrato y estimación de costo aceptada. Documentar resultado y actualizar este ADR; no describir el retrieval lexical de demo como RAG vectorial ni como fuente institucional.

Referencias: [arquitectura RAG](../arquitectura/rag-architecture.md), [privacidad](../seguridad/privacy.md), [arquitectura del sistema](../arquitectura/system-architecture.md).
