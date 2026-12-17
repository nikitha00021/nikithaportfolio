import json
import os
from pathlib import Path
from typing import Any
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.responses import HTMLResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.staticfiles import StaticFiles
from secrets import compare_digest

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "portfolio.json"
ADMIN_USER = os.getenv("ADMIN_USER", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "change-this-password")

app = FastAPI(title="Personal Portfolio", version="1.0.0")
security = HTTPBasic()
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

def read_data() -> dict[str, Any]:
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)

def write_data(data: dict[str, Any]) -> None:
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    temp_file = DATA_FILE.with_suffix(".tmp")
    temp_file.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    temp_file.replace(DATA_FILE)

def require_admin(credentials: HTTPBasicCredentials = Depends(security)):
    valid_user = compare_digest(credentials.username, ADMIN_USER)
    valid_password = compare_digest(credentials.password, ADMIN_PASSWORD)
    if not (valid_user and valid_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect admin username or password",
            headers={"WWW-Authenticate": "Basic"},
        )
    return credentials.username

@app.get("/", response_class=HTMLResponse)
def home():
    return (BASE_DIR / "static" / "index.html").read_text(encoding="utf-8")

@app.get("/admin", response_class=HTMLResponse)
def admin(_: str = Depends(require_admin)):
    return (BASE_DIR / "static" / "admin.html").read_text(encoding="utf-8")

@app.get("/api/portfolio")
def get_portfolio():
    return read_data()

@app.put("/api/portfolio")
def update_portfolio(data: dict[str, Any], _: str = Depends(require_admin)):
    # Basic shape validation prevents accidentally replacing the portfolio with invalid data.
    required = {"name", "role", "tagline", "about", "education", "skills", "projects", "languages", "certifications", "contact"}
    missing = required - set(data.keys())
    if missing:
        raise HTTPException(status_code=422, detail=f"Missing fields: {', '.join(sorted(missing))}")
    if not isinstance(data["contact"], dict):
        raise HTTPException(status_code=422, detail="contact must be an object")
    write_data(data)
    return {"ok": True, "message": "Portfolio updated successfully."}

@app.get("/health")
def health():
    return {"status": "ok"}
