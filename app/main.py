from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.core.logger import log
from app.core.config import Settings
from app.core.database import init_db
from app.routers import tasks, system, ui
from app.services.task_service import start_scheduler

settings = Settings()

app = FastAPI(
    title="AutoServe Automation Platform",
    version="1.0"
)

@app.on_event("startup")
async def startup():
    log.info("🚀 AutoServe starting...")
    await init_db()
    start_scheduler()
    log.info("📦 Database initialized & scheduler started.")

# Static files
app.mount("/static", StaticFiles(directory="app/ui/static"), name="static")

# Routers
app.include_router(tasks.router, prefix="/tasks", tags=["Tasks"])
app.include_router(system.router, prefix="/system", tags=["System"])
app.include_router(ui.router)   # 👈 THIS OWNS "/"
