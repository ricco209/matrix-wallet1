from fastapi import FastAPI, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Статические файлы
app.mount("/static", StaticFiles(directory="static"), name="static")

# HTML шаблоны
templates = Jinja2Templates(directory="templates")


@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


# TON Connect Manifest
@app.get("/tonconnect-manifest.json")
async def tonconnect_manifest():
    return FileResponse(
        "static/tonconnect-manifest.json",
        media_type="application/json"
    )
@app.get("/api/status")
async def api_status():
    return {
        "status": "ok",
        "message": "Matrix Wallet API is running"
    }