"""Retrieval local y determinista sobre documentos mock no oficiales."""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path

MOCK_DIRECTORY = Path(__file__).resolve().parent.parent / "docs" / "mock_oficial"
_WORD_PATTERN = re.compile(r"[^\W_]+", re.UNICODE)
_STOP_WORDS = {
    "a", "al", "algun", "alguna", "algunas", "algunos", "como", "con",
    "cuando", "de", "del", "desde", "donde", "el", "ella", "ellas", "ellos",
    "en", "es", "esa", "ese", "eso", "esta", "este", "esto", "la", "las",
    "lo", "los", "mi", "mis", "para", "por", "que", "se", "sin", "su",
    "sus", "un", "una", "unas", "uno", "unos", "y",
}
_SYNONYMS = {
    "comienza": "inicio",
    "comienzan": "inicio",
    "comenzar": "inicio",
    "empieza": "inicio",
    "empiezan": "inicio",
    "inicia": "inicio",
    "inician": "inicio",
    "clases": "clase",
    "fechas": "fecha",
    "requisitos": "requisito",
    "reinscribirse": "reinscripcion",
}
_NON_OFFICIAL_NOTICE = "Fuente no oficial — documento de ejemplo (mock)."


@dataclass(frozen=True)
class MockSection:
    filename: str
    document_title: str
    heading: str
    text: str

    @property
    def reference(self) -> str:
        return f"docs/mock_oficial/{self.filename} — sección: {self.heading}"


def _flush_section(
    sections: list[MockSection],
    filename: str,
    document_title: str,
    heading: str,
    lines: list[str],
) -> None:
    text = "\n".join(lines).strip()
    if text and not heading.casefold().startswith("cita esperada"):
        sections.append(
            MockSection(
                filename=filename,
                document_title=document_title,
                heading=heading,
                text=text,
            )
        )


def _parse_document(path: Path) -> list[MockSection]:
    sections: list[MockSection] = []
    document_title = path.stem.replace("_", " ")
    heading = "Introducción"
    lines: list[str] = []

    for line in path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if not match:
            lines.append(line)
            continue

        level, title = len(match.group(1)), match.group(2)
        if level == 1 and not sections and not lines:
            document_title = title
            heading = title
            continue

        _flush_section(sections, path.name, document_title, heading, lines)
        lines = []
        heading = title

    _flush_section(sections, path.name, document_title, heading, lines)
    return sections


def load_mock_sections(directory: Path = MOCK_DIRECTORY) -> list[MockSection]:
    """Carga solo Markdown mock del directorio dedicado; excluye su README."""
    sections: list[MockSection] = []
    for path in sorted(directory.glob("*.md")):
        if path.name.lower() == "readme.md":
            continue
        sections.extend(_parse_document(path))
    return sections


def _normalize_word(word: str) -> str:
    normalized = unicodedata.normalize("NFKD", word.lower())
    return "".join(char for char in normalized if not unicodedata.combining(char))


def _tokens(text: str) -> set[str]:
    result = set()
    for match in _WORD_PATTERN.finditer(text):
        word = _normalize_word(match.group())
        if word and word not in _STOP_WORDS:
            result.add(_SYNONYMS.get(word, word))
    return result


def retrieve_mock_sections(
    question: str,
    sections: list[MockSection] | None = None,
    limit: int = 2,
) -> list[MockSection]:
    """Rankea secciones por coincidencia lexical, sin proveedores ni persistencia."""
    query_tokens = _tokens(question)
    if not query_tokens or limit <= 0:
        return []

    candidates = []
    for section in sections if sections is not None else load_mock_sections():
        title_tokens = _tokens(f"{section.document_title} {section.heading}")
        content_tokens = _tokens(section.text)
        score = sum(2 for token in query_tokens & title_tokens)
        score += len(query_tokens & content_tokens)
        if score:
            candidates.append((score, section.filename, section.heading, section))

    candidates.sort(key=lambda candidate: (-candidate[0], candidate[1], candidate[2]))
    return [candidate[3] for candidate in candidates[:limit]]


def format_demo_answer(sections: list[MockSection]) -> str:
    if not sections:
        return (
            "No encontré coincidencias en los documentos de ejemplo. "
            "No puedo confirmar información oficial sobre esta consulta."
        )

    excerpts = []
    for section in sections:
        text = re.sub(r"(?m)^\s*>\s?", "", section.text).strip()
        text = re.sub(r"\n{3,}", "\n\n", text)
        excerpts.append(
            f"{section.heading}\n{text}\nCita: {section.reference}\n{_NON_OFFICIAL_NOTICE}"
        )
    return (
        "Modo demo: estos fragmentos provienen únicamente de documentos de ejemplo.\n\n"
        + "\n\n".join(excerpts)
    )
