# YouTube Agent

Reads your research file, studies what is gaining views fastest in that category over the past
week, writes original scripts for **one long-form video (16:9)** and **one YouTube Short (9:16)**,
makes both narrated slide videos, and uploads them.

## 1. Add your research file
Put it next to `agent.py` and set `research_file` in `config.json` (.md, .txt, .pdf or .docx).
Leave `category_id` empty to let the agent pick the category from that file.

## 2. Get the keys
1. Google Cloud Console: create a project and enable **YouTube Data API v3**.
2. Credentials > Create API key. This is `YOUTUBE_API_KEY` (starts with `AIza...`).
3. Set up the OAuth consent screen, then create an **OAuth client ID** of type **Desktop app**.
   Download it and rename it to `client_secret.json`.
   Set the consent screen to "In production": in "Testing", sign-in expires after 7 days.
4. Create a free Gemini API key (`GEMINI_API_KEY`) in Google AI Studio (https://aistudio.google.com/apikey).
5. Copy `.env.example` to `.env` and paste both keys.

## 3. Run (Python 3.10+)
    pip install -r requirements.txt
    python auth.py                        # once: choose your channel
    python agent.py --dry-run             # makes both long & short in out/ without uploading
    python agent.py --dry-run --format short
    python agent.py                       # makes and uploads both long & short

Videos upload as **public** by default (`"privacy": "public"` in `config.json`).
To upload as private drafts for manual review first, change `"privacy"` to `"private"`.

## 4. Run weekly on GitHub (automatic)
`.github/workflows/weekly.yml` is scheduled to run every **Monday at 10:00 AM IST** (`30 4 * * 1`).
In your GitHub repo: **Settings > Secrets and variables > Actions**, add:
- `GEMINI_API_KEY`
- `YOUTUBE_API_KEY`
- `YOUTUBE_TOKEN_JSON` (the full contents of `token.json` created by `auth.py`)

**Never upload `.env`, `client_secret.json` or `token.json` to GitHub.**
Uploading through the website does not apply `.gitignore`.

## Before you monetize
YouTube does not monetize mass-produced or templated videos. Add your own insight, examples,
visuals or voice instead of publishing every draft unchanged.
