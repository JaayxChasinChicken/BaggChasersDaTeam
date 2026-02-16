from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os

app = FastAPI(title="Bagg Chasers Da Team")

# Setup templates directory
templates = Jinja2Templates(directory="templates")

# Create static files directory if needed
if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    """
    Main page with Vercel Web Analytics integrated
    """
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "title": "Bagg Chasers Da Team"}
    )


@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    """
    About page with Vercel Web Analytics integrated
    """
    return templates.TemplateResponse(
        "about.html",
        {"request": request, "title": "Bagg Chasers Da Team"}
    )


@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy", "service": "bagg-chasers-da-team"}


@app.get("/api/info")
async def api_info():
    """
    API information endpoint
    """
    return {
        "name": "Bagg Chasers Da Team API",
        "version": "1.0.0",
        "analytics": "Vercel Web Analytics enabled"
    }
