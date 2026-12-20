# Instructions for Gemini CLI in this project

This is Meet IRL, a small Flask web app by Deniz, who is learning Python. Keep it simple:
- Plain Python and Flask only. No new frameworks, no JavaScript build tools, no database.
- Explain each change in simple words, and add short comments to new code.
- Data stays in the three CSV files in `DATA_DIR` (see `data.py`).
- Keep the `/healthz` route and port 8000.
- Do not change `Dockerfile` or `.github/` unless Deniz asks.
- New packages: add them to `requirements.txt` with an exact version (`name==1.2.3`).
- Never put passwords, keys or tokens in the code.
- Before saying a change is done, run `python -m compileall -q .` to catch syntax errors.
