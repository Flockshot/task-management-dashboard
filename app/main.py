from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, JSONResponse
from contextlib import asynccontextmanager
from os import makedirs

from app.core.database import engine, Base
from app.api.auth.router import router as auth_router
from app.api.projects.router import router as projects_router
from app.api.tasks.router import router as tasks_router
from app.core.exceptions import AppException


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(title="Project and Task Management System", lifespan=lifespan)

@app.exception_handler(AppException)
async def app_error_handler(request: Request, exc: AppException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error_code": exc.error_code, "message": exc.message},
        headers=getattr(exc, "headers", None)
    )

# Ensure static and templates dirs exist (if starting from root)
makedirs("static/css", exist_ok=True)
makedirs("templates", exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Include routers
app.include_router(auth_router)
app.include_router(projects_router)
app.include_router(tasks_router)

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})

@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.get("/signup", response_class=HTMLResponse)
async def signup_page(request: Request):
    return templates.TemplateResponse("signup.html", {"request": request})

@app.get("/forget-password", response_class=HTMLResponse)
async def forget_password_page(request: Request):
    return templates.TemplateResponse("forget_password.html", {"request": request})

@app.get("/change-password", response_class=HTMLResponse)
async def change_password_page(request: Request):
    return templates.TemplateResponse("change_password.html", {"request": request})
