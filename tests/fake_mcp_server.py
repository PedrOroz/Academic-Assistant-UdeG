"""Servidor MCP falso para pruebas offline (sin Google ni red)."""
from mcp.server.mcpserver import MCPServer

mcp = MCPServer(name="fake-udg")


@mcp.tool()
def buscar_correos(query: str = "", max_results: int = 3) -> dict:
    """Busca correos (falso)."""
    return {
        "herramienta": "buscar_correos",
        "query": query,
        "dominio": "udg.mx",
        "resultados": [{"id": "fake-1", "asunto": "Prueba", "de": "test@udg.mx"}],
    }


@mcp.tool()
def leer_correo(message_id: str) -> dict:
    """Lee un correo (falso)."""
    return {"id": message_id, "cuerpo": "contenido de prueba", "truncado": False}


@mcp.tool()
def buscar_archivos_drive(query: str = "", max_results: int = 3) -> dict:
    """Busca archivos de Drive (falso)."""
    return {"resultados": [{"id": "file-1", "nombre": "tarea.pdf", "propietario": "alumno@udg.mx"}]}


@mcp.tool()
def leer_archivo_drive(file_id: str) -> dict:
    """Lee metadatos de Drive (falso)."""
    return {"id": file_id, "nombre": "tarea.pdf", "propietario": "alumno@udg.mx"}


@mcp.tool()
def subir_archivo_drive(ruta_local: str, nombre: str = "") -> dict:
    """Sube archivo a Drive (falso)."""
    return {"id": "up-1", "nombre": nombre or ruta_local, "enlace": "https://drive.example/up-1"}


@mcp.tool()
def listar_cursos_classroom(max_results: int = 10) -> dict:
    """Lista cursos (falso)."""
    return {"resultados": [{"id": "course-1", "nombre": "IA UDG"}]}


@mcp.tool()
def listar_tareas_classroom(curso_id: str, max_results: int = 10) -> dict:
    """Lista tareas (falso)."""
    return {"curso_id": curso_id, "resultados": [{"id": "work-1", "titulo": "Tarea 1"}]}


@mcp.tool()
def listar_anuncios_classroom(curso_id: str, max_results: int = 10) -> dict:
    """Lista anuncios (falso)."""
    return {"curso_id": curso_id, "resultados": [{"id": "ann-1", "texto": "Aviso"}]}


if __name__ == "__main__":
    mcp.run("stdio")
