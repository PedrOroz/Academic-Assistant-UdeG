# Planteamiento del problema

## Problema a validar

Un estudiante puede necesitar revisar correo institucional, Classroom, Drive y sitios o documentos universitarios para responder preguntas cotidianas sobre su actividad académica. La fragmentación potencial aumenta el esfuerzo de búsqueda y el riesgo de pasar por alto contexto o fechas. El repositorio formula este problema, pero no incluye investigación de usuarios ni datos que cuantifiquen su frecuencia, severidad o impacto.

## Usuarios afectados

- Estudiantes que administran varias materias y canales.
- Estudiantes con conectividad, accesibilidad o carga de trabajo que hace costosa la búsqueda dispersa.
- Personal de apoyo que recibe preguntas recurrentes sobre fuentes y fechas; no se presume que usará el producto ni que compartirá datos.

## Consecuencia potencial

Una respuesta incompleta o una fecha equivocada puede causar confusión o decisiones académicas perjudiciales. Por eso el sistema no debe presentar orientación generada como aviso oficial ni tomar acciones irreversibles.

## Evidencia y límites de la evidencia

La motivación está documentada en el [README del repositorio](../../../README.md), que enumera correo, Drive, Classroom y documentos institucionales como fuentes dispersas. Los documentos de `docs/mock_oficial/` son expresamente ejemplos no oficiales. No se hallaron entrevistas, métricas de pérdida de fechas, aval de UDG/LEO ni acuerdos de acceso a sistemas.

La situación técnica confirma un prototipo local parcial, no una solución integral: una UI PySide6 consulta offline documentos mock con retrieval léxico y citas de archivo/sección; el organizador usa datos sintéticos. Existe un loop CLI separado con Bedrock Converse/MCP/OAuth, pero la UI no lo invoca. No hay FastAPI, persistencia, RAG vectorial ni corpus oficial; `gmail_read.py` aún devuelve un stub.

## Hipótesis de producto

Si un estudiante consulta una interfaz que combina únicamente sus fuentes autorizadas y un corpus oficial curado, con citas, vigencia y límites explícitos, entonces reducirá tiempo de búsqueda sin depender de afirmaciones no verificadas.

## Preguntas de descubrimiento

1. ¿Qué tareas de búsqueda son frecuentes y cuáles causan consecuencias reales?
2. ¿Qué fuentes y dominios utilizan los participantes, y cuáles tienen autorización de acceso?
3. ¿Qué nivel de detalle en citas y consentimiento genera confianza?
4. ¿Qué datos no deberían enviarse a un modelo externo?
5. ¿Qué responsable institucional podría gobernar el corpus y atender correcciones?

## No objetivos

- Afirmar que existe integración institucional o acceso oficial a LEO.
- Automatizar trámites, calificaciones, inscripciones o comunicaciones.
- Suponer que la allowlist exacta `udg.mx` / `alumnos.udg.mx` autentica la identidad del usuario o equivale a autorización institucional.

Véase [usuarios objetivo](target-users.md), [historias](../mvp/user-stories.md) y [plan piloto](../mvp/pilot-plan.md).
