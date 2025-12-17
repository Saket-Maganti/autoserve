from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

router = APIRouter()
templates = Jinja2Templates(directory="app/ui/templates")

@router.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request}
    )

@router.get("/ui/tasks", response_class=HTMLResponse)
async def tasks(request: Request):
    return templates.TemplateResponse(
        "tasks.html",
        {"request": request}
    )

@router.get("/ui/tasks/create", response_class=HTMLResponse)
async def create_task(request: Request):
    return templates.TemplateResponse(
        "create_task.html",
        {"request": request}
    )

@router.get("/ui/health", response_class=HTMLResponse)
async def health(request: Request):
    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request}
    )
