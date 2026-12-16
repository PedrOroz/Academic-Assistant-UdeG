"""Pruebas offline de dominios, scopes Google y herramientas MCP."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT))

from mcp_client import MCPToolClient  # noqa: E402
from tools import gmail_auth  # noqa: E402
from tools import gmail_mcp_server as server  # noqa: E402

EXPECTED_SCOPES = {
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/drive.metadata.readonly",
    "https://www.googleapis.com/auth/classroom.courses.readonly",
    "https://www.googleapis.com/auth/classroom.coursework.me.readonly",
    "https://www.googleapis.com/auth/classroom.announcements.readonly",
}

EXPECTED_MCP_TOOLS = {
    "buscar_correos",
    "leer_correo",
    "buscar_archivos_drive",
    "leer_archivo_drive",
    "listar_cursos_classroom",
    "listar_tareas_classroom",
    "listar_anuncios_classroom",
}


class TestGoogleAccessPolicy(unittest.TestCase):
    def test_accepts_only_the_two_allowed_udg_domains(self):
        self.assertEqual(server.ALLOWED_DOMAINS, {"udg.mx", "alumnos.udg.mx"})

        for address in ("alumna@udg.mx", "alumno@alumnos.udg.mx", "ALUMNO@ALUMNOS.UDG.MX"):
            with self.subTest(address=address):
                self.assertTrue(server._udg_email(address))

        for address in (
            "user@notudg.mx",
            "user@udg.mx.example.com",
            "user@alumnos.udg.mx.example.com",
            "user@other.edu.mx",
            "user@fakealumnos.udg.mx",
            "user@@udg.mx",
        ):
            with self.subTest(address=address):
                self.assertFalse(server._udg_email(address))

    def test_message_and_drive_owner_validation_accept_both_domains(self):
        for address in ("student@udg.mx", "student@alumnos.udg.mx"):
            with self.subTest(address=address):
                self.assertTrue(server._message_udg_ok({"from": address}))
                self.assertTrue(server._drive_owner_allowed({"owners": [{"emailAddress": address}]}))

        self.assertFalse(server._message_udg_ok({"from": "student@udg.mx.example.com"}))
        self.assertFalse(
            server._drive_owner_allowed({"owners": [{"emailAddress": "student@other.edu.mx"}]})
        )

    def test_gmail_search_query_includes_both_allowed_domains(self):
        query = server._udg_query("beca")
        self.assertIn("from:*@udg.mx", query)
        self.assertIn("to:*@udg.mx", query)
        self.assertIn("from:*@alumnos.udg.mx", query)
        self.assertIn("to:*@alumnos.udg.mx", query)
        self.assertTrue(query.endswith("beca"))

    def test_auth_and_mcp_require_exact_read_only_scopes(self):
        self.assertEqual(set(gmail_auth.SCOPES), EXPECTED_SCOPES)
        self.assertEqual(set(server.SCOPES), EXPECTED_SCOPES)
        self.assertEqual(set(gmail_auth.SCOPES), set(server.SCOPES))

    def test_old_drive_file_scope_is_rejected(self):
        legacy_scope = "https://www.googleapis.com/auth/drive.file"
        self.assertIn(legacy_scope, gmail_auth._extra_scopes(gmail_auth.SCOPES + [legacy_scope]))
        with tempfile.TemporaryDirectory() as temp_dir:
            token_path = Path(temp_dir) / "token.json"
            token_path.write_text(
                json.dumps({"scopes": server.SCOPES + [legacy_scope]}),
                encoding="utf-8",
            )
            with patch.object(server, "TOKEN_PATH", token_path):
                with self.assertRaisesRegex(server.ConfigError, "autorizar"):
                    server._validate_scopes()


class TestProductionMCPTools(unittest.TestCase):
    def test_server_exposes_only_the_read_only_allowlist(self):
        client = MCPToolClient(
            sys.executable,
            ["-m", "tools.gmail_mcp_server"],
            cwd=ROOT,
            name="production-readonly",
        ).start(timeout=40)
        try:
            names = {item["toolSpec"]["name"] for item in client.specs()}
        finally:
            self.assertTrue(client.stop())

        self.assertEqual(names, EXPECTED_MCP_TOOLS)
        for forbidden in ("subir_archivo_drive", "editar", "eliminar", "borrar", "crear"):
            with self.subTest(forbidden=forbidden):
                self.assertFalse(any(forbidden in name.lower() for name in names))


if __name__ == "__main__":
    unittest.main(verbosity=2)
