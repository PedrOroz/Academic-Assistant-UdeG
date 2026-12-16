"""Interfaz PySide6 local para el piloto técnico offline."""
from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path

from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPlainTextEdit,
    QPushButton,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from demo_knowledge import format_demo_answer, load_mock_sections, retrieve_mock_sections

ROOT = Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class DemoTask:
    title: str
    due_label: str
    status: str


DEMO_TASKS = (
    DemoTask("Leer calendario de ejemplo", "Fecha ficticia: 2026-12-18", "Demo"),
    DemoTask("Revisar requisitos mock", "Fecha ficticia: 2026-12-21", "Demo"),
)


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Academic Assistant — Demo técnica")
        self.resize(960, 680)
        self.mock_sections = load_mock_sections()
        self.demo_tasks = DEMO_TASKS

        central = QWidget(self)
        layout = QVBoxLayout(central)
        self.demo_banner = QLabel(
            "MODO DEMO · FUENTE NO OFICIAL · NO INGRESES DATOS PERSONALES · "
            "SIN CONEXIÓN A GOOGLE NI AWS"
        )
        self.demo_banner.setObjectName("demoBanner")
        self.demo_banner.setWordWrap(True)
        layout.addWidget(self.demo_banner)

        self.tabs = QTabWidget()
        self.tabs.addTab(self._build_chat_tab(), "Chat")
        self.tabs.addTab(self._build_sources_tab(), "Fuentes")
        self.tabs.addTab(self._build_connections_tab(), "Conexiones")
        self.tabs.addTab(self._build_organizer_tab(), "Organizador")
        layout.addWidget(self.tabs)
        self.setCentralWidget(central)

    def _build_chat_tab(self) -> QWidget:
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.addWidget(
            QLabel(
                "Pregunta sobre los documentos mock. La respuesta muestra citas; "
                "no es información oficial de la UDG."
            )
        )
        self.chat_transcript = QPlainTextEdit()
        self.chat_transcript.setObjectName("chatTranscript")
        self.chat_transcript.setReadOnly(True)
        self.chat_transcript.setPlainText(
            "Modo demo: retrieval local, sin Bedrock, Google ni datos personales."
        )
        layout.addWidget(self.chat_transcript)

        self.chat_input = QLineEdit()
        self.chat_input.setObjectName("chatInput")
        self.chat_input.setPlaceholderText("Ejemplo: ¿cuándo inicia el calendario escolar?")
        self.chat_input.returnPressed.connect(self.submit_question)
        layout.addWidget(self.chat_input)

        self.send_button = QPushButton("Consultar")
        self.send_button.clicked.connect(self.submit_question)
        layout.addWidget(self.send_button)
        return tab

    def _build_sources_tab(self) -> QWidget:
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.addWidget(
            QLabel("Corpus disponible en esta demo: exclusivamente documentos mock.")
        )
        self.sources_view = QPlainTextEdit()
        self.sources_view.setObjectName("sourcesView")
        self.sources_view.setReadOnly(True)
        entries = []
        for section in self.mock_sections:
            entries.append(
                f"FUENTE NO OFICIAL — {section.filename}\n"
                f"Sección: {section.heading}\n"
                f"Referencia: {section.reference}"
            )
        self.sources_view.setPlainText("\n\n".join(entries) or "No hay documentos mock.")
        layout.addWidget(self.sources_view)
        return tab

    def _build_connections_tab(self) -> QWidget:
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.addWidget(QLabel("Estado real de conexiones; nada se conecta en modo demo."))
        self.connections_status = QPlainTextEdit()
        self.connections_status.setObjectName("connectionsStatus")
        self.connections_status.setReadOnly(True)
        self.connections_status.setPlainText(
            "Google Workspace: No conectado — sin iniciar OAuth.\n"
            "Classroom: No conectado — se usan solo tareas sintéticas.\n"
            "AWS Bedrock: No conectado — respuestas locales sobre documentos mock."
        )
        layout.addWidget(self.connections_status)
        layout.addWidget(
            QLabel(
                "Las conexiones reales requieren una acción explícita, autorización "
                "y revisión de permisos; no están habilitadas en este piloto."
            )
        )
        return tab

    def _build_organizer_tab(self) -> QWidget:
        tab = QWidget()
        layout = QVBoxLayout(tab)
        self.organizer_notice = QLabel(
            "Tareas sintéticas de demostración; no provienen de Classroom y no generan recordatorios."
        )
        layout.addWidget(self.organizer_notice)
        table = QTableWidget(len(self.demo_tasks), 3)
        table.setHorizontalHeaderLabels(["Tarea", "Fecha", "Estado"])
        table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        for row, task in enumerate(self.demo_tasks):
            table.setItem(row, 0, QTableWidgetItem(task.title))
            table.setItem(row, 1, QTableWidgetItem(task.due_label))
            table.setItem(row, 2, QTableWidgetItem(f"{task.status} · Sintética"))
        table.resizeColumnsToContents()
        layout.addWidget(table)
        return tab

    def submit_question(self) -> None:
        question = self.chat_input.text().strip()
        if not question:
            return

        matches = retrieve_mock_sections(question, self.mock_sections)
        answer = format_demo_answer(matches)
        transcript = self.chat_transcript.toPlainText()
        self.chat_transcript.setPlainText(
            f"{transcript}\n\nTú: {question}\n\nAsistente (modo demo):\n{answer}"
        )
        self.chat_input.clear()
        self.chat_transcript.verticalScrollBar().setValue(
            self.chat_transcript.verticalScrollBar().maximum()
        )


def main() -> int:
    app = QApplication.instance() or QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
