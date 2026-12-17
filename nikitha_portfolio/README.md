# Personal Portfolio — FastAPI

A responsive editorial-style portfolio with a protected `/admin` editor.

## Requirements
- Python 3.10+
- FastAPI
- Uvicorn

## Run locally

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

Set your own admin password before starting the app.

**Windows PowerShell**
```powershell
$env:ADMIN_USER="admin"
$env:ADMIN_PASSWORD="choose-a-strong-password"
uvicorn main:app --reload
```

**macOS/Linux**
```bash
export ADMIN_USER="admin"
export ADMIN_PASSWORD="choose-a-strong-password"
uvicorn main:app --reload
```

Open:
- Public portfolio: http://127.0.0.1:8000
- Admin editor: http://127.0.0.1:8000/admin

The browser asks for the admin username and password when you open `/admin`.
The starter fallback password in code is intentionally marked `change-this-password`; do not use it for a deployed site. Always set `ADMIN_PASSWORD`.

## Edit content
Use the `/admin` page. Simple fields can be edited directly. Education, skills, projects, languages, and certifications are JSON text areas. Preserve valid JSON syntax and the field names shown in the editor.

Portfolio data is stored in `data/portfolio.json`.

## Personal details included
The starter content reflects the details provided: B.Tech 2024–2028 (currently 3rd year), Sree Vidhya Junior College, Proddatur (2022–2024), Jeevan Jyothi High School, Proddatur (Class 5–10; 10th completed 2022), editing as a personal creative interest, no certifications completed yet, and English/Telugu.
Email, WhatsApp, and Instagram are left blank until you add your own details.

## Before publishing
- Change the admin password and use HTTPS.
- Use a production ASGI server setup and keep backups of `data/portfolio.json`.
- Do not expose the development server directly to the public internet.
