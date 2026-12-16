# Plan de piloto

## Propósito

Obtener feedback técnico especializado sobre una demo local antes de considerar cohortes más amplias. La actividad actual no es un estudio aprobado ni un piloto institucional: usa exclusivamente ejemplos sintéticos/mock y no requiere cuentas, datos personales ni servicios externos.

## Prerrequisitos de autorización

- Patrocinador y responsable institucional nombrados.
- Revisión legal/privacidad de datos educativos, propósito, consentimiento, retención y derechos.
- Revisión OAuth/Google verification/scopes; el servidor actual solicita `drive.metadata.readonly` para Drive. Tokens previos con `drive.file` deben volver a autorizarse.
- Revisión de transmisión y tratamiento de datos por Bedrock, región elegida, contratos/DPA y controles disponibles.
- Corpus oficial con responsable, procedencia, licencia, vigencia y proceso de corrección.
- Plan de respuesta a incidentes y soporte; protocolo para participantes y exclusión.
- Aprobación de instrumentos de investigación y reclutamiento.

Si falta alguno de estos puntos, cualquier actividad posterior con cuentas o datos reales se pospone. La revisión técnica local descrita aquí no satisface ni sustituye estas aprobaciones.

## Población y método propuestos

- **Primera ronda de feedback técnico:** representantes y alumnos de Ciencias Computacionales. No se fija tamaño ni duración de reclutamiento en este documento.
- **Método actual:** ejecutar la app PySide6 offline, consultar documentos mock, revisar las citas/avisos y probar el organizador sintético; recoger feedback técnico sin recopilar contenido personal.
- **Cohortes posteriores:** otras carreras se consideran solo tras revisar e incorporar el feedback de Ciencias Computacionales y completar las autorizaciones aplicables.
- **Uso de cuentas/datos reales:** no permitido en esta etapa; requiere un protocolo y aprobaciones separados.

## Tareas piloto

1. Consultar una fecha ficticia del calendario mock y abrir la referencia de archivo/sección.
2. Comprobar que una consulta sin coincidencias se abstiene de afirmar un dato oficial.
3. Identificar el aviso persistente de modo demo/fuente no oficial.
4. Confirmar que conexiones Google y AWS aparecen no conectadas y el organizador usa tareas sintéticas sin recordatorios.
5. Valorar navegación, legibilidad y utilidad para feedback técnico; no probar datos reales ni iniciar OAuth.

## Métricas y umbrales propuestos

Para la revisión técnica, registrar feedback cualitativo sobre usabilidad, pertinencia de resultados, comprensión de citas y claridad de los límites. Esta señal no demuestra exactitud institucional, seguridad multiusuario ni aceptación de otras carreras. Los umbrales de una evaluación formal deben definirse antes de reclutar o probar con datos reales.

## Protección de participantes

- No solicitar conexiones OAuth; la aplicación de escritorio no las inicia.
- No recolectar contraseñas ni tokens mediante formulario.
- Minimizar consultas y conservar solo métricas agregadas cuando sea posible.
- No recolectar cuentas, contenido de conversaciones para evaluación, contraseñas ni tokens.
- Informar que el asistente no es un canal de decisiones o avisos oficiales.
- Evitar consultas sobre calificaciones, becas o situaciones sensibles no cubiertas por el protocolo.

## Cierre y decisión

Incorporar el feedback técnico de Ciencias Computacionales y verificar las correcciones antes de considerar a otras carreras. Esa expansión requiere autorizaciones aplicables y un plan de evaluación separado; no implica que la demo esté aprobada para uso institucional. Véase [roadmap Fase 2](../producto/product-roadmap.md) y [privacidad](../seguridad/privacy.md).
