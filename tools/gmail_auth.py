"""Login OAuth de Google (una sola vez) — Gmail, Drive y Classroom UDG.

Uso:
    python -m tools.gmail_auth          # abre el navegador y guarda el token
    python -m tools.gmail_auth --check  # valida el token y muestra la cuenta

Requiere `.secrets/credentials.json` (cliente OAuth de tipo Desktop de
Google Cloud, con las APIs habilitadas y los scopes solicitados). El
token queda en `.secrets/token.json` con permisos 600 y nunca se sube
a Git: `.secrets/` está en `.gitignore`.

Este script no forma parte del servidor MCP: se corre a mano.
"""
import argparse
import json
import os
import sys
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

ROOT = Path(__file__).resolve().parent.parent
SECRETS_DIR = Path(os.environ.get("GMAIL_SECRETS_DIR", ROOT / ".secrets"))
CREDENTIALS_PATH = Path(os.environ.get("GMAIL_CREDENTIALS_PATH", SECRETS_DIR / "credentials.json"))
TOKEN_PATH = Path(os.environ.get("GMAIL_TOKEN_PATH", SECRETS_DIR / "token.json"))

GMAIL_READONLY = "https://www.googleapis.com/auth/gmail.readonly"
DRIVE_FILE = "https://www.googleapis.com/auth/drive.file"
CLASSROOM_COURSES_READONLY = "https://www.googleapis.com/auth/classroom.courses.readonly"
CLASSROOM_COURSEWORK_ME_READONLY = "https://www.googleapis.com/auth/classroom.coursework.me.readonly"
CLASSROOM_STUDENT_SUBMISSIONS_ME_READONLY = "https://www.googleapis.com/auth/classroom.student-submissions.me.readonly"
CLASSROOM_ANNOUNCEMENTS_READONLY = "https://www.googleapis.com/auth/classroom.announcements.readonly"
CLASSROOM_COURSEWORKMATERIALS_READONLY = "https://www.googleapis.com/auth/classroom.courseworkmaterials.readonly"
CLASSROOM_TOPICS_READONLY = "https://www.googleapis.com/auth/classroom.topics.readonly"

# Scopes que pide el agente. Cambiar esta lista obliga a reautorizar.
SCOPES = [
    GMAIL_READONLY,
    DRIVE_FILE,
    CLASSROOM_COURSES_READONLY,
    CLASSROOM_COURSEWORK_ME_READONLY,
    CLASSROOM_STUDENT_SUBMISSIONS_ME_READONLY,
    CLASSROOM_ANNOUNCEMENTS_READONLY,
    CLASSROOM_COURSEWORKMATERIALS_READONLY,
    CLASSROOM_TOPICS_READONLY,
]

ALLOWED_SCOPES = set(SCOPES) | {
    "openid",
    "email",
    "profile",
    "https://www.googleapis.com/auth/userinfo.email",
    "https://www.googleapis.com/auth/userinfo.profile",
}

MISSING_CREDENTIALS = f"""No existe {CREDENTIALS_PATH}.

Pasos (una sola vez, en Google Cloud):
  1. Crea/usa el proyecto en https://console.cloud.google.com
  2. Habilita Gmail API, Google Drive API y Google Classroom API.
  3. Configura la pantalla de consentimiento OAuth (External + tu cuenta
     de prueba, o publica la app para que el token no expire cada 7 días).
  4. En Credenciales, crea un cliente OAuth de tipo "Desktop app" y
     descarga el JSON.
  5. Guardalo como {CREDENTIALS_PATH} y vuelve a correr este script.
"""


def _fail(message: str) -> None:
    print(message, file=sys.stderr)
    raise SystemExit(1)


def _save_token(creds) -> None:
    TOKEN_PATH.parent.mkdir(parents=True, exist_ok=True)
    TOKEN_PATH.write_text(creds.to_json(), encoding="utf-8")
    try:
        TOKEN_PATH.chmod(0o600)
    except OSError:
        pass


def _extra_scopes(granted) -> list[str]:
    return sorted(set(granted) - ALLOWED_SCOPES)


def _missing_scopes(granted) -> list[str]:
    return sorted(set(SCOPES) - set(granted))


def login() -> None:
    if not CREDENTIALS_PATH.exists():
        _fail(MISSING_CREDENTIALS)
    SECRETS_DIR.mkdir(parents=True, exist_ok=True)
    os.environ["OAUTHLIB_RELAX_TOKEN_SCOPE"] = "1"
    flow = InstalledAppFlow.from_client_secrets_file(str(CREDENTIALS_PATH), SCOPES)
    creds = flow.run_local_server(
        port=0,
        open_browser=True,
        authorization_prompt_message=(
            "Abriendo el navegador para autorizar Google (Gmail, Drive, "
            "Classroom; solo lectura y archivos propios). Si no se abre, visita: {url}"
        ),
        success_message="Listo. Ya puedes cerrar esta pestaña.",
    )
    granted = set(creds.scopes or [])
    missing = _missing_scopes(granted)
    extra = _extra_scopes(granted)
    if extra:
        _fail(f"Google concedió permisos de más: {extra}. No se guarda el token.")
    _save_token(creds)
    print(f"Token guardado en {TOKEN_PATH}.")
    if missing:
        print("Advertencia: faltaron scopes:", ", ".join(missing))
    print("Scopes:", ", ".join(sorted(granted)))


def check() -> None:
    if not TOKEN_PATH.exists():
        _fail(f"No existe {TOKEN_PATH}. Corre: {sys.executable} -m tools.gmail_auth")
    raw = json.loads(TOKEN_PATH.read_text(encoding="utf-8"))
    granted = set(raw.get("scopes") or [])
    extra = _extra_scopes(granted)
    if extra:
        _fail(f"El token tiene permisos de más: {extra}")
    missing = _missing_scopes(granted)
    creds = Credentials.from_authorized_user_file(str(TOKEN_PATH))
    if not creds.valid:
        if creds.expired and creds.refresh_token:
            creds.refresh(Request())
            _save_token(creds)
            granted = set(creds.scopes or granted)
            missing = _missing_scopes(granted)
        else:
            _fail("El token no es válido; vuelve a autorizar.")
    try:
        profile = (
            build("gmail", "v1", credentials=creds, cache_discovery=False)
            .users()
            .getProfile(userId="me")
            .execute()
        )
    except HttpError as exc:
        _fail(f"Gmail devolvió HTTP {getattr(getattr(exc, 'resp', None), 'status', '?')}.")
    print(f"Token válido para: {profile.get('emailAddress')}")
    if missing:
        print("FALTAN scopes (vuelve a correr gmail_auth sin --check):")
        for scope in missing:
            print(f"- {scope}")
        raise SystemExit(2)
    print("Scopes presentes:")
    for scope in sorted(granted & set(SCOPES)):
        print(f"- {scope}")
    print("Permisos extra de escritura: no")


def main() -> None:
    parser = argparse.ArgumentParser(description="Login OAuth de Google para el agente UDG.")
    parser.add_argument("--check", action="store_true", help="Valida el token existente sin abrir el navegador.")
    args = parser.parse_args()
    check() if args.check else login()


if __name__ == "__main__":
    main()
