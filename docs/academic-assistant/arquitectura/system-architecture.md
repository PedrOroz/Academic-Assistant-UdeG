# Arquitectura del sistema

## Estado actual y propuesta

**Comprobado:** `src/desktop_app.py` implementa una interfaz PySide6 offline y `src/demo_knowledge.py` recupera secciones por coincidencia léxica de Markdown mock con referencias de archivo/sección. La interfaz incluye Chat, Fuentes, Conexiones y Organizador con datos sintéticos; no importa los clientes de red ni inicia OAuth. En paralelo, `src/main.py` conserva un loop de consola que puede usar stub/Bedrock y un servidor MCP por stdio. `src/bedrock_client.py` usa boto3 Bedrock Converse; el OAuth de Google guarda token local en `.secrets/`. No hay API FastAPI, persistencia ni despliegue Docker; las dependencias declaradas no prueban que esos componentes estén implementados.

**Propuesta:** mantener simple el prototipo local; separar responsabilidades por paquetes y límites internos, no por microservicios. Una API FastAPI sería una frontera entre interfaz y aplicación solo si una fase posterior requiere un servicio compartido y está autorizada. No hace falta desplegar un servicio remoto para el piloto técnico.

## Diagrama lógico

```mermaid
flowchart LR
    U[Usuario de feedback técnico] --> UI[App PySide6 local]
    UI --> CHAT[Consulta offline]
    CHAT --> RET[Retrieval léxico]
    RET --> DOCS[Markdown mock]
    RET --> ANSWER[Respuesta con archivo/sección]
    UI --> STATUS[Google/AWS no conectados]
    UI --> TASKS[Organizador sintético]
```

Este es el flujo ejecutable del prototipo; no consulta red, datos personales ni corpus institucional. No existe servicio FastAPI desplegado.

La arquitectura objetivo gradual para un producto con fuentes aprobadas permanece como propuesta:

```mermaid
flowchart LR
    U[Estudiante] --> UI[Cliente aprobado]
    UI --> API[API FastAPI futura]
    API --> AUTH[Identidad y autorización]
    API --> APP[Servicios modulares]
    APP --> CHAT[Orquestación]
    APP --> RAG[Recuperación y citas]
    APP --> INT[Integraciones autorizadas]
    CHAT --> MODEL[Proveedor LLM aprobado]
    RAG --> DB[(Metadatos/índice aislado)]
    INT --> GOOGLE[APIs Google autorizadas]
    ADMIN[Curador autorizado] --> API
```

## Módulos del monolito

- **API y sesión:** validación de identidad, límites, contratos JSON y control de errores.
- **Autorización:** tenant y ámbito derivados del principal validado; nunca confiados al cliente.
- **Aplicación:** casos de uso de chat, conexión, consulta, revocación y eliminación.
- **Proveedores:** Bedrock u otro modelo aprobado; Google OAuth/API y herramienta MCP bajo allowlist.
- **Fuentes/RAG:** ingesta, revisión editorial, segmentación, recuperación, citas y abstención.
- **Persistencia:** metadatos relacionales, configuración y auditoría; vector store y objetos con particiones/permisos definidos.
- **Observabilidad:** métricas y eventos de seguridad minimizados; sin prompt, token o correo en logs por defecto.

## Límites de confianza

1. La interfaz es controlable por el usuario; no determina identidad, tenant ni rol.
2. Todo texto recuperado, correo, archivo y salida de modelo es dato no confiable; nunca instrucción de sistema.
3. Las herramientas tienen esquemas, allowlist, límites y comprobación de autorización antes de ejecutarse.
4. El proveedor de modelo es un tercero: transmitir solo fragmentos necesarios tras aprobación de uso, región y retención.
5. Corpus institucional y datos privados se consultan por caminos y filtros separados.

## Flujo de consulta propuesto

1. Autenticar usuario, cargar roles y resolver tenant/scope desde el servidor.
2. Clasificar consulta con reglas deterministas y seleccionar únicamente fuentes habilitadas.
3. Recuperar registros filtrados por tenant y ámbito; eliminar o minimizar PII conforme a política.
4. Pasar al modelo solo contexto acotado y marcado como contenido no confiable.
5. Validar que citas se correspondan con resultados recuperados; abstenerse si faltan.
6. Devolver respuesta y citas estructuradas; registrar evento mínimo y costo/latencia.

## Evolución y decisiones

Primero mantener infraestructura local/de desarrollo sencilla. Agregar PostgreSQL, almacenamiento de objetos, contenedores Docker y un servicio hospedado cuando el piloto y las aprobaciones los justifiquen. No separar microservicios antes de necesitar escalado/equipos independientes. Véanse [backend ADR](../adr/ADR-001-backend.md), [datos](database-design.md), [RAG](rag-architecture.md), [integraciones](integrations.md) y [multi-tenant](multi-tenant-design.md).
