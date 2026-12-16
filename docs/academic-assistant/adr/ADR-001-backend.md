# ADR-001: Backend modular y frontera de API

- **Estado:** propuesta para validar; no implementada.
- **Fecha:** 2026-12-15.
- **Contexto:** el repositorio tiene un loop de consola que puede llamar Bedrock/MCP y una app PySide6 local de feedback técnico que consulta Markdown mock offline. No existe API FastAPI ni necesidad confirmada de servicio compartido. Una persona mantendrá el producto.

## Decisión propuesta

Mantener Python en un **monolito modular** y conservar la app desktop offline para el prototipo actual. Añadir FastAPI como frontera de aplicación solo cuando se confirme la necesidad de servicio compartido y exista autorización para procesar datos. Mantener adaptadores reemplazables para LLM, Google/MCP, almacenamiento y recuperación; no convertir automáticamente la API en servicio público.

## Alternativas

| Alternativa | Ventajas | Costos/riesgos |
|---|---|---|
| CLI con Bedrock directo (actual) | menor complejidad, modo stub y pruebas rápidas | interfaz limitada, sin API compartida ni autorización de servidor |
| Monolito modular + FastAPI | una persona puede desplegarlo; separación UI/dominio; facilita autorización central | nuevo código, hardening y operación de API |
| Microservicios | escalado independiente y límites de equipos | despliegue/observabilidad/red/seguridad complejos; no hay necesidad validada |
| Cliente desktop llama Bedrock directamente | poco backend inicial | secretos, política y datos quedan en el cliente; autorización multiusuario difícil |

## Consecuencias

- Centralizar autorización y validación de herramientas en servidor si hay modo compartido.
- No enviar claves AWS al cliente desktop.
- Mantener proveedor LLM detrás de interfaz para evaluar costo, región y privacidad.
- Validar accesibilidad y empaquetado Windows; PySide6 ya es el canal del prototipo local, no una integración institucional.
- Aceptar costo de API y controles de despliegue solo cuando el piloto los requiera.

## Condiciones para reconsiderar

Revisar si hay requisitos institucionales de despliegue, escala medida, conectividad offline, costo de operación, o restricciones que favorezcan un cliente local distinto. No dividir servicios por anticipación.

Referencias: [arquitectura](../arquitectura/system-architecture.md), [stack](../desarrollo/tech-stack.md), [roadmap](../producto/product-roadmap.md).
