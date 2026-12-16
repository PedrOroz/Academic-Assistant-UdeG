"""Pruebas de interfaz PySide6 en modo offscreen y sin servicios externos."""
import os
import sys
import unittest
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from PySide6.QtCore import QTimer  # noqa: E402
from PySide6.QtWidgets import QApplication, QTableWidget  # noqa: E402
from desktop_app import MainWindow  # noqa: E402


class TestDesktopApp(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_window_exposes_chat_sources_connections_and_organizer(self):
        window = MainWindow()
        try:
            self.assertEqual(
                [window.tabs.tabText(i) for i in range(window.tabs.count())],
                ["Chat", "Fuentes", "Conexiones", "Organizador"],
            )
            self.assertIn("MODO DEMO", window.demo_banner.text())
            self.assertIn("NO OFICIAL", window.demo_banner.text())
            self.assertIn("NO INGRESES DATOS PERSONALES", window.demo_banner.text())
        finally:
            window.close()

    def test_main_reuses_existing_qapplication(self):
        QTimer.singleShot(0, self.app.quit)

        from desktop_app import main

        self.assertEqual(main(), 0)

    def test_chat_answers_from_mock_with_citation_and_demo_label(self):
        window = MainWindow()
        try:
            window.chat_input.setText("calendario escolar")
            window.send_button.click()

            transcript = window.chat_transcript.toPlainText()
            self.assertIn("Fuente no oficial", transcript)
            self.assertIn("calendario_escolar_2026B_mock.md", transcript)
            self.assertIn("MODO DEMO", window.demo_banner.text())
        finally:
            window.close()

    def test_connections_are_unavailable_and_organizer_tasks_are_synthetic(self):
        window = MainWindow()
        try:
            self.assertIn("No conectado", window.connections_status.toPlainText())
            self.assertIn("sin iniciar OAuth", window.connections_status.toPlainText())
            self.assertIn("sintéticas", window.organizer_notice.text().lower())
            self.assertTrue(all("ficticia" in task.due_label.lower() for task in window.demo_tasks))
            table = window.findChild(QTableWidget)
            self.assertIsNotNone(table)
            self.assertTrue(
                all("Sintética" in table.item(row, 2).text() for row in range(table.rowCount()))
            )
        finally:
            window.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
