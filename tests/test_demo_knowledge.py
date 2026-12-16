"""Pruebas offline del retrieval demo sobre documentos mock."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from demo_knowledge import format_demo_answer, load_mock_sections, retrieve_mock_sections  # noqa: E402


class TestDemoKnowledge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sections = load_mock_sections()

    def test_extracts_mock_sections_with_file_and_heading_references(self):
        result = retrieve_mock_sections("inicio de clases", self.sections)

        self.assertTrue(result)
        self.assertEqual(result[0].filename, "calendario_escolar_2026B_mock.md")
        self.assertIn("Fechas de ejemplo", result[0].heading)
        self.assertIn("Inicio de clases", result[0].text)
        self.assertTrue(result[0].reference.startswith("docs/mock_oficial/"))

    def test_demo_answer_cites_mock_source_and_marks_it_unofficial(self):
        result = retrieve_mock_sections("inicio de clases", self.sections)
        answer = format_demo_answer(result)

        self.assertIn("Fuente no oficial", answer)
        self.assertIn("calendario_escolar_2026B_mock.md", answer)
        self.assertIn("Fechas de ejemplo", answer)
        self.assertIn("17 de agosto de 2026", answer)

    def test_unknown_question_abstains_instead_of_inventing_an_official_answer(self):
        result = retrieve_mock_sections("astronomía intergaláctica", self.sections)
        answer = format_demo_answer(result)

        self.assertEqual(result, [])
        self.assertIn("No encontré", answer)
        self.assertIn("no puedo confirmar información oficial", answer.lower())

    def test_retrieval_does_not_surface_expected_citation_fixtures_as_answers(self):
        result = retrieve_mock_sections("requisitos de reinscripción", self.sections)

        self.assertTrue(result)
        self.assertEqual(result[0].heading, "Requisitos de ejemplo")
        self.assertFalse(any("Cita esperada" in section.heading for section in result))

    def test_loader_uses_only_the_existing_mock_documents(self):
        filenames = {section.filename for section in self.sections}

        self.assertEqual(
            filenames,
            {
                "becas_mock.md",
                "calendario_escolar_2026B_mock.md",
                "reinscripcion_mock.md",
            },
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
