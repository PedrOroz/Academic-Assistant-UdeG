# Plan reformulado: asistente académico de IA para alumnos de la UDG

**Autor:** Pedro Orozco, estudiante de Ingeniería en la Universidad de Guadalajara.
**Fecha:** 12 de diciembre de 2026.
**Estado:** reformulación del proyecto original de agente personal. El núcleo técnico se conserva; cambia el producto, el usuario y el criterio de éxito.
**Prototipo existente:** servidor MCP local conectado a la API de Gmail con OAuth de solo lectura (`gmail.readonly`), token funcionando y modelo capaz de leer correos. Esqueleto en Python con Amazon Bedrock (Converse), perfil de personalidad en JSON y diseño de RAG híbrido con redacción de datos sensibles.

---

## 1. La idea en una frase

Un asistente académico personal que, con el consentimiento del alumno y permisos de **solo lectura**, conecta su correo institucional, Google Classroom y Drive para que no pierda entregas, entienda sus materiales de estudio y resuelva trámites con fuentes oficiales citadas.

No es un chatbot genérico ni una copia de un agente comercial. Es una capa de asistencia sobre las herramientas que el alumno de la UDG ya usa todos los días: su cuenta institucional de Google Workspace.

## 2. El problema

La información que determina si un alumno aprueba, se inscribe a tiempo o pierde una beca vive dispersa:

- **Google Classroom:** tareas, fechas de entrega, anuncios de profesores, calificaciones.
- **Correo institucional:** avisos de coordinación, trámites, becas, cambios de horario, exámenes extraordinarios.
- **Drive:** apuntes, PDFs, presentaciones y documentos de cada materia.
- **Fuentes oficiales:** reglamentos, calendario escolar, requisitos y fechas de trámites.

El alumno revisa cada fuente por separado, cuando se acuerda. El costo de no revisar es concreto: una entrega perdida, un trámite vencido, una fecha de examen que nadie le avisó. Un asistente general de IA no resuelve esto porque no conoce el contexto del alumno; un chatbot institucional de preguntas frecuentes tampoco, porque no sabe qué materias cursa ni qué entregas tiene esta semana.

## 3. La propuesta

El asistente combina dos tipos de conocimiento, y la distinción es el corazón del diseño:

| Tipo | Fuente | Ejemplo |
|---|---|---|
| **Contexto personal del alumno** | Su Gmail, Classroom y Drive institucionales, con su consentimiento y solo lectura | "Tienes dos entregas esta semana: el proyecto de Redes II el jueves y el problemario de Ecuaciones el viernes." |
| **Conocimiento oficial de la universidad** | Corpus curado y versionado de reglamentos, calendario y trámites | "La reinscripción cierra el día X, según el calendario escolar 2026B" — con cita al documento fuente. |

Sobre esa base, cuatro funciones:

### 3.1 Resumen académico (la función ancla)
Un resumen diario o semanal, generado a petición o programado: entregas próximas, correos importantes de profesores y coordinación, exámenes cercanos y avisos de trámites con fecha límite. Es la función que justifica abrir el asistente cada día y la más fácil de medir: entregas no perdidas.

### 3.2 Estudio desde los materiales del alumno (RAG personal)
El alumno pregunta sobre sus apuntes y PDFs de una materia; el asistente busca los fragmentos relevantes y responde **citando el documento y la página o sección**. Sirve para repasar, generar guías de estudio y detectar qué temas no ha cubierto. Nunca se envía el documento entero al modelo: solo los fragmentos recuperados, con redacción previa de datos sensibles.

### 3.3 Trámites y reglamentos (RAG oficial)
Preguntas sobre inscripciones, becas, servicio social, titulación, calendario y reglamentos, respondidas **únicamente** desde el corpus oficial curado, siempre con cita. Si la respuesta no está en el corpus, el asistente lo dice y deriva a la instancia correcta. Inventar una fecha o un requisito está prohibido por diseño, no por buena voluntad del modelo.

### 3.4 Modos de estudio (la personalización, con propósito)
La idea original de personalidades creadas por el usuario se reformula como modos de estudio con reglas fijas:

- **Tutor socrático:** guía con preguntas y pistas; no entrega la solución.
- **Examinador:** genera preguntas tipo parcial desde los materiales y califica las respuestas del alumno.
- **Resumidor:** condensa apuntes en guías, esquemas y tarjetas de repaso.
- **Tutor de programación:** ayuda a depurar y entender código, sin escribir la tarea completa.

El alumno puede ajustar tono y nivel de detalle dentro de cada modo, pero ningún ajuste puede reescribir las reglas del sistema ni las de integridad académica. El perfil es dato, nunca una orden.

## 4. Integridad académica (línea de diseño, no de marketing)

El asistente **tutorea; no hace la tarea ni resuelve exámenes**. En concreto:

- No redacta trabajos completos para entregar ni resuelve evaluaciones en curso.
- En modo tutor, explica conceptos, da ejemplos análogos y revisa el razonamiento del alumno.
- Toda respuesta sobre materiales cita su fuente, para que el alumno pueda verificar.
- Las reglas viven en las instrucciones fijas del sistema, fuera del alcance de la personalización del usuario y del contenido de correos o documentos, que siempre se trata como datos no confiables, nunca como instrucciones.

Esta línea es la que hace el proyecto aprobable por una universidad y defendible ante profesores.

## 5. Privacidad y permisos

- **Consentimiento explícito por alumno.** Nadie es conectado por defecto; cada alumno autoriza su propia cuenta.
- **Solo lectura, garantizado por el alcance OAuth**, no solo por el código: `gmail.readonly` y alcances equivalentes de lectura para Classroom y Drive. El token no puede enviar, borrar ni modificar, aunque el modelo lo intentara.
- **Mínimo privilegio por herramienta:** el servidor MCP expone solo herramientas de lectura (`buscar_correos`, `leer_correo`, `listar_entregas`, `buscar_documentos`). Lo que no existe como herramienta, el modelo no lo puede invocar.
- **Datos sensibles:** redacción de datos personales (CURP, RFC, cuentas, teléfonos) antes de indexar o enviar fragmentos al modelo. Los documentos del alumno se aíslan por usuario; ningún alumno puede ver fragmentos de otro.
- **Sin entrenamiento con datos del alumno:** el modelo en la nube (Amazon Bedrock) no usa los datos para entrenar modelos base; aun así se minimiza lo que sale de la máquina o del entorno controlado: fragmentos redactados, no documentos completos.
- **Retención y borrado:** al revocar el consentimiento se borran token, documentos indexados, fragmentos y vectores del alumno, con registro de auditoría.
- **Marco legal:** el diseño debe alinearse con la Ley Federal de Protección de Datos Personales en Posesión de los Particulares y con las políticas de la propia universidad; el piloto requiere el visto bueno de la instancia universitaria que lo adopte antes de conectar cuentas reales de alumnos.

## 6. Arquitectura

Se conserva la arquitectura ya construida y probada en el prototipo, con los ajustes que exige pasar de un usuario a muchos:

```
Alumno → Interfaz (web/móvil) → Agente (loop) → Modelo (Amazon Bedrock, Converse)
                                      ↓  ↑
                                 Herramientas MCP de solo lectura
                    Gmail · Classroom · Drive · RAG personal · RAG oficial
```

- **Modelo:** Amazon Bedrock, pago por token, sin infraestructura siempre encendida. Presupuesto inicial: los 150 USD en créditos de AWS del autor, con alarmas de gasto.
- **Herramientas:** servidores MCP por fuente (Gmail ya funcionando en local; Classroom y Drive con el mismo patrón OAuth de solo lectura). Cada servidor valida alcance, limita resultados y devuelve metadatos y fragmentos, no buzones completos.
- **RAG con dos corpus separados:** el personal, aislado por alumno, y el oficial, curado y versionado por la universidad o por el equipo del piloto con fuentes verificables. Nunca se mezclan: una respuesta de trámite no puede salir de los apuntes de un alumno.
- **Ingesta híbrida:** primero local o en entorno controlado, con redacción probada; la nube privada (S3 privado con KMS, IAM por usuario, secretos gestionados) solo cuando los controles estén verificados. Interfaces `DocumentStore` y `VectorStore` para cambiar el backend sin reescribir el pipeline.
- **Multiusuario desde el diseño del piloto:** autenticación institucional, aislamiento por alumno, límites de uso por cuenta y registro de auditoría. Esto es lo que más cambia respecto al prototipo personal, y es trabajo de ingeniería, no de modelo.
- **Voz (después del MVP):** texto a voz y voz a texto (Amazon Polly y Transcribe) solo cuando el núcleo funcione; útil para accesibilidad, no para la primera versión.

## 7. Piloto propuesto

No se propone un asistente para toda la universidad. Se propone un piloto acotado, medible y reversible:

- **Alcance:** una carrera o un grupo de materias, 20 a 30 alumnos voluntarios, un periodo escolar.
- **Funciones del piloto:** resumen académico, estudio desde materiales con citas y trámites desde corpus oficial limitado (calendario y trámites más frecuentes). Modos de estudio en versión básica: tutor y resumidor.
- **Requisitos de la universidad:** un responsable institucional, acceso al corpus oficial vigente, visto bueno de privacidad y un canal para que los profesores de las materias piloto conozcan las reglas de integridad académica.
- **Métricas de éxito:**
  - Entregas y fechas críticas detectadas a tiempo (reportadas por los alumnos y contrastadas con Classroom).
  - Preguntas de trámites resueltas con cita correcta, medidas con un conjunto de preguntas de prueba con respuesta conocida.
  - Adopción semanal: porcentaje de alumnos del piloto que usan el resumen cada semana.
  - Cero incidentes de privacidad y cero respuestas de trámites sin fuente.
- **Criterio de salida:** si las métricas no se cumplen, el piloto se detiene y los datos de los alumnos se borran. Si se cumplen, se decide con evidencia si escalar a más carreras.

## 8. Plan de trabajo

**Fase 0 — Prototipo personal (hecho / en curso)**
- [x] Esqueleto en Python con Bedrock y loop de herramientas.
- [x] Servidor MCP local de Gmail con OAuth de solo lectura; token funcionando y modelo leyendo correos reales.
- [ ] Sacar la app de Google del modo de prueba para que el token no expire cada semana.
- [ ] Confirmar la llamada real a Bedrock con el modelo elegido.

**Fase 1 — MVP académico personal (semanas 1–3)**
- [ ] Herramientas MCP de Classroom y Drive, solo lectura, mismo patrón OAuth.
- [ ] Resumen académico semanal generado desde correo + Classroom.
- [ ] RAG personal sobre apuntes de una materia, con citas y redacción de datos sensibles.
- [ ] Corpus oficial mínimo: calendario escolar y trámites frecuentes, con citas obligatorias.
- [ ] Modos tutor y resumidor con reglas fijas de integridad académica.

**Fase 2 — Preparación del piloto (semanas 4–6)**
- [ ] Interfaz mínima web, autenticación y aislamiento por alumno.
- [ ] Consentimiento, revocación y borrado de datos funcionando de extremo a extremo.
- [ ] Conjunto de evaluación: preguntas de trámites y de materiales con respuesta verificada; medición de citas correctas y de negativas correctas cuando no hay fuente.
- [ ] Documento de privacidad e integridad académica para la instancia universitaria.

**Fase 3 — Piloto (un periodo escolar)**
- [ ] 20–30 alumnos voluntarios, métricas semanales, ajustes de corpus y de modos de estudio.
- [ ] Informe final con evidencia para decidir si escalar.

## 9. Riesgos y cómo se enfrentan

| Riesgo | Mitigación |
|---|---|
| Respuestas inventadas sobre trámites o fechas | Corpus oficial cerrado, cita obligatoria, negativa explícita si no hay fuente, evaluación con preguntas de respuesta conocida |
| Uso para hacer tarea o copiar en exámenes | Reglas fijas de integridad académica fuera del alcance del usuario; modo tutor que guía sin entregar soluciones |
| Filtración de datos de alumnos | Solo lectura por alcance OAuth, aislamiento por usuario, redacción previa, borrado al revocar, auditoría |
| Correos o documentos con instrucciones maliciosas (inyección de prompts) | Todo contenido externo se trata como datos, nunca como instrucciones; herramientas limitadas a lectura |
| Costos de modelo fuera de control | Pago por token, límites por alumno, alarmas de presupuesto, sin servidores siempre encendidos |
| Dependencia de una sola persona | Código documentado, arquitectura con interfaces, piloto acotado que la universidad puede continuar o detener |

## 10. Qué se conserva y qué cambia respecto al proyecto original

**Se conserva:** el loop de agente, Bedrock, los servidores MCP de solo lectura, el RAG híbrido con redacción, la personalización como perfiles separados de las reglas del sistema y la disciplina de presupuesto.

**Cambia:** el usuario (alumnos de la UDG, no un usuario genérico), las fuentes (cuenta institucional: Gmail, Classroom, Drive y corpus oficial), la personalización (modos de estudio con reglas académicas), el criterio de éxito (entregas no perdidas y trámites resueltos con fuente, no parecido con un producto comercial) y las obligaciones (privacidad de muchos alumnos, integridad académica y gobernanza universitaria).

El proyecto deja de ser una copia de garaje de un agente comercial y se convierte en lo que el prototipo ya demostró saber hacer: conectar, con permiso y solo lectura, el contexto real de una persona para ayudarla a no perder lo importante. Aplicado a un alumno, eso tiene nombre propio y un piloto que lo puede probar.
