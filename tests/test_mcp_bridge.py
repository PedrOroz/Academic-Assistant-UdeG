"""Prueba offline del puente MCP: sin credenciales ni llamadas a Google."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from mcp_client import MCPToolClient  # noqa: E402

EXPECTED = {
    "buscar_correos",
    "leer_correo",
    "buscar_archivos_drive",
    "leer_archivo_drive",
    "subir_archivo_drive",
    "listar_cursos_classroom",
    "listar_tareas_classroom",
    "listar_anuncios_classroom",
}


class TestMCPBridge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = MCPToolClient(
            sys.executable,
            ["-m", "tests.fake_mcp_server"],
            cwd=ROOT,
            name="fake",
        ).start(timeout=40)

    @classmethod
    def tearDownClass(cls):
        cls.client.stop()

    def test_specs_para_bedrock(self):
        specs = {item["toolSpec"]["name"]: item for item in self.client.specs()}
        self.assertEqual(set(specs), EXPECTED)
        schema = specs["buscar_correos"]["toolSpec"]["inputSchema"]["json"]
        self.assertEqual(schema.get("type"), "object")
        self.assertNotIn("$schema", schema)

    def test_llamada_buscar_correos(self):
        resultado = self.client.as_tools()["buscar_correos"](query="prueba", max_results=2)
        self.assertEqual(resultado["dominio"], "udg.mx")
        self.assertEqual(len(resultado["resultados"]), 1)

    def test_llamada_drive_classroom(self):
        tools = self.client.as_tools()
        drive = tools["buscar_archivos_drive"](query="tarea")
        curso = tools["listar_cursos_classroom"]()
        tareas = tools["listar_tareas_classroom"](curso_id="course-1")
        self.assertEqual(drive["resultados"][0]["propietario"], "alumno@udg.mx")
        self.assertEqual(curso["resultados"][0]["nombre"], "IA UDG")
        self.assertEqual(tareas["curso_id"], "course-1")

    def test_herramienta_desconocida_devuelve_error(self):
        resultado = self.client.call_tool("no_existe", {})
        self.assertIn("error", resultado)


if __name__ == "__main__":
    unittest.main(verbosity=2)
