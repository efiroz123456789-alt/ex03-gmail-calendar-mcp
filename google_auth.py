"""Load Google credentials from the private folder (created in L05).

The secrets never live in this project. The folder is read from the
environment variable GOOGLE_PRIVATE_DIR. This module never opens a
browser and never prints anything (stdout belongs to the MCP protocol).
"""

import os
from functools import lru_cache
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/gmail.modify",
    "https://www.googleapis.com/auth/calendar",
]


class AuthError(RuntimeError):
    """Raised when the private folder or token.json is missing or invalid."""


def private_dir() -> Path:
    raw = os.environ.get("GOOGLE_PRIVATE_DIR", "").strip()
    if not raw:
        raise AuthError("GOOGLE_PRIVATE_DIR is not set. Point it to the private folder.")
    folder = Path(raw).expanduser()
    if not folder.is_dir():
        raise AuthError("GOOGLE_PRIVATE_DIR must point to a folder, not a file.")
    return folder


def get_credentials() -> Credentials:
    token_path = private_dir() / "token.json"
    if not token_path.exists():
        raise AuthError("token.json not found. Run: uv run authorize.py")
    creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)
    if creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
        except Exception as exc:  # invalid_grant etc.
            raise AuthError(
                "Could not refresh token.json (invalid_grant?). "
                "Run: uv run authorize.py to renew it."
            ) from exc
        token_path.write_text(creds.to_json(), encoding="utf-8")
    if not creds.valid:
        raise AuthError("token.json is not valid. Run: uv run authorize.py")
    return creds


@lru_cache(maxsize=1)
def gmail():
    return build("gmail", "v1", credentials=get_credentials(), cache_discovery=False)


@lru_cache(maxsize=1)
def calendar():
    return build("calendar", "v3", credentials=get_credentials(), cache_discovery=False)
