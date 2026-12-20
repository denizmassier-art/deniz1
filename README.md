# Meet IRL

Organise meetups with your friends and groups. Live at https://deniz1.massieresdl.com (password protected).

## How it is built

| File | What it does |
| --- | --- |
| `app.py` | The web pages: one function per page (`/friends`, `/groups`, `/meetups` ...) |
| `data.py` | The lists, the checks, and saving/loading the three CSV files |
| `templates/` | The HTML of each page; `base.html` is the frame with the menu |
| `requirements.txt` | Python packages (Flask, gunicorn) with exact versions |
| `Dockerfile` | How the server builds and starts the app. Don't change it unless you have to |
| `.github/workflows/deploy.yml` | Checks the code and puts it live after every push to main |

## Run it on your MacBook

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:8000. Your test data goes into the folder `data/` (not uploaded to GitHub).

## Put it live

```bash
git add -A
git commit -m "what you changed"
git push
```
About 2 minutes later it is live. Watch it on GitHub under **Actions**: green = live, red = the old version keeps running and the log says why.
To see the app's log: Actions -> Check and deploy -> Run workflow -> `logs`.

## Rules the server needs

- Keep the `/healthz` page: the server checks it after every deploy.
- The app listens on port 8000 (gunicorn in the Dockerfile does this).
- Keep data only in `DATA_DIR` (on the server that is `/data`).
- Never put passwords or keys in the code.
