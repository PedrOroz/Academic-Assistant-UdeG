"""Herramienta buscar_correos — solo lectura.

Stub con la interfaz que usará el agente. La implementación real
es el siguiente paso: servidor MCP de Gmail o API de Google con
OAuth2 (alcance de solo lectura). No hay credenciales aquí.
"""


def buscar_correos(query: str, max_results: int = 5) -> dict:
    """Busca correos por texto. Devuelve metadatos, no inventa contenido."""
    return {
        "herramienta": "buscar_correos",
        "query": query,
        "max_results": max_results,
        "estado": "stub: conecta aquí el servidor MCP de Gmail o la API de Google (OAuth2, solo lectura)",
        "resultados": [],
    }
