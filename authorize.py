"""One-time Google sign-in: creates token.json in GOOGLE_PRIVATE_DIR.

Run only when token.json is missing or expired (invalid_grant):
    $env:GOOGLE_PRIVATE_DIR = "C:\\secrets"
    uv run authorize.py
A browser opens - sign in with the test-user account and approve.
The MCP server itself never opens a browser.
"""

import sys

from google_auth_oauthlib.flow import InstalledAppFlow

from google_auth import SCOPES, AuthError, private_dir


def find_client_file(folder):
    candidates = sorted(folder.glob("client_secret*.json"))
    if (folder / "credentials.json").exists():
        candidates.append(folder / "credentials.json")
    if not candidates:
        raise AuthError(f"No client_secret*.json or credentials.json in {folder}")
    return candidates[0]


def main() -> int:
    try:
        folder = private_dir()
        client_file = find_client_file(folder)
    except AuthError as exc:
        print(f"Error: {exc}")
        return 1
    print(f"Using client file: {client_file.name}. A browser window will open...")
    flow = InstalledAppFlow.from_client_secrets_file(str(client_file), SCOPES)
    creds = flow.run_local_server(port=0, prompt="consent", access_type="offline")
    (folder / "token.json").write_text(creds.to_json(), encoding="utf-8")
    print(f"token.json saved in {folder}. Scopes: {', '.join(SCOPES)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
