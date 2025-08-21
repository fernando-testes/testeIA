from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.requests import Request
from pathlib import Path

from .core.config import settings
from .db import create_db_and_tables
from .routers.auth import router as auth_router
from .routers.patients import router as patients_router
from .routers.records import router as records_router


APP_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = APP_DIR / "templates"


app = FastAPI(title="Medical Record App")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static and templates (optional minimal UI)
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

static_dir = APP_DIR / "static"
static_dir.mkdir(parents=True, exist_ok=True)
app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")


@app.on_event("startup")
def on_startup() -> None:
    db_dir = Path.cwd() / "data"
    db_dir.mkdir(parents=True, exist_ok=True)
    create_db_and_tables()


@app.get("/")
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(patients_router, prefix="/patients", tags=["patients"])
app.include_router(records_router, prefix="/patients", tags=["records"])  # nested under patients

