from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from contextlib import asynccontextmanager
from app.api import endpoints, settings as settings_api, simulation
from app.core.config import settings
from app.services.detector import streamer
from app.core.database import create_db_and_tables
from pathlib import Path
import uvicorn

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    create_db_and_tables()
    yield
    # Shutdown
    streamer.stop()

app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION, lifespan=lifespan)

# Mount static files
app.mount("/static", StaticFiles(directory=settings.STATIC_DIR), name="static")

# Templates
templates = Jinja2Templates(directory=settings.TEMPLATE_DIR)

# Include API router
app.include_router(endpoints.router, prefix="/api")
app.include_router(settings_api.router, prefix="/api/settings", tags=["settings"])
app.include_router(simulation.router, prefix="/api/simulation", tags=["simulation"])

@app.get("/")
def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="landing.html", context={"title": settings.PROJECT_NAME})

@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": settings.PROJECT_NAME,
        "model_weights_present": Path(settings.MODEL_PATH).is_file(),
        "model_loaded": streamer.model is not None,
        "model_error": streamer.model_error,
    }

@app.get("/dashboard")
def read_dashboard(request: Request):
    return templates.TemplateResponse(request=request, name="dashboard.html", context={"title": settings.PROJECT_NAME + " - Dashboard"})

@app.get("/mission-brief")
def read_mission_brief(request: Request):
    return templates.TemplateResponse(request=request, name="mission_brief.html", context={"title": settings.PROJECT_NAME + " - Mission Brief"})

@app.get("/settings")
def read_settings(request: Request):
    return templates.TemplateResponse(request=request, name="settings.html", context={"title": settings.PROJECT_NAME + " - Settings"})

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
