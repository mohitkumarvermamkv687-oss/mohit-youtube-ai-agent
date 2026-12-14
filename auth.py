"""Run once on your computer: signs in to your channel and creates token.json."""
from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow

root = Path(__file__).resolve().parent
flow = InstalledAppFlow.from_client_secrets_file(
    str(root / "client_secret.json"), ["https://www.googleapis.com/auth/youtube.upload"])
(root / "token.json").write_text(flow.run_local_server(port=0).to_json())
print("Saved token.json")
