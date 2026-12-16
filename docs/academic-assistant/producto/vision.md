# Visión de producto

## Estado y propósito

Academic Assistant es el nombre provisional de un asistente académico orientado a estudiantes de la Universidad de Guadalajara. La visión describe un producto futuro, no una capacidad institucional existente ni una funcionalidad ya disponible en este repositorio.

## Visión

Ayudar a cada estudiante a encontrar y comprender información académica relevante, en español y desde fuentes identificables, sin sustituir sus plataformas universitarias, su criterio ni a las autoridades competentes.

## Principios de producto

1. **Fuentes antes que certeza:** cada afirmación académica debe poder rastrearse a una fuente, versión y fecha; ante falta de evidencia, el asistente lo declara.
2. **Consentimiento y control:** conexiones optativas, alcance comprensible, desconexión y eliminación visibles.
3. **Mínimo acceso:** pedir únicamente los permisos indispensables y conservar la menor cantidad de datos.
4. **Separación estricta:** nunca mezclar contenido privado de un estudiante con otro estudiante o con corpus institucional.
5. **Humano en control:** sin enviar, subir, borrar, modificar, inscribir ni presentar trámites en el MVP.
6. **Integridad académica:** orientar y explicar; no hacer evaluaciones ni impersonar a estudiantes.
7. **Transparencia:** diferenciar resultados de Google, fuentes institucionales validadas, documentos mock y respuestas generadas.
8. **Entrega incremental:** priorizar un producto mantenible por una persona antes de añadir servicios distribuidos.

## Resultado esperado para estudiantes

Un estudiante puede preguntar por tareas, avisos o una regla publicada y recibir una síntesis breve con enlaces a los recursos que tiene permiso de consultar. La experiencia no promete fechas correctas si la fuente es ambigua, no oficial o desactualizada.

La primera ronda del prototipo no prueba aún ese resultado con fuentes académicas reales: se limita a feedback técnico de representantes y estudiantes de Ciencias Computacionales, en modo offline y con documentos mock. La participación de otras carreras se contempla únicamente después de incorporar ese feedback y obtener autorizaciones.

## Métricas que se validarán

- Tasa de preguntas resueltas con fuente visible y vigente.
- Exactitud de extracción de fechas frente a la fuente original.
- Tiempo y pasos necesarios para encontrar una fuente.
- Comprensión del consentimiento y de los límites de la respuesta.
- Errores de autorización, cruces entre tenants e incidentes de privacidad.
- Satisfacción y confianza reportada por participantes del piloto.

Las métricas y umbrales de piloto son propuestas, sujetas a aprobación y a una línea base de la Fase 0; no describen resultados medidos.

## Límites

No es una plataforma oficial UDG, sistema de control escolar, asesoría legal, canal de emergencias ni motor de decisiones de becas o inscripciones. Cualquier integración con UDG/LEO dependerá de un responsable, API documentada, contrato y autorización institucional. Ver [problem statement](problem-statement.md), [MVP](../mvp/mvp-scope.md) y [roadmap](product-roadmap.md).
