from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
from app.routes.generate import router as generate_router
from app.config.settings import settings
from app.utils.logger import logger

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION
)
app.mount("/assets", StaticFiles(directory="static/assets"), name="assets")
@app.get("/")
async def serve_frontend():
    return FileResponse("static/index.html")
# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve generated sites folder as static files
# This allows instant preview at http://127.0.0.1:8000/previews/...
# We use absolute path to ensure accuracy across environments
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
generated_sites_path = os.path.join(BASE_DIR, "generated_sites")

if not os.path.exists(generated_sites_path):
    os.makedirs(generated_sites_path)

app.mount("/previews", StaticFiles(directory=generated_sites_path), name="previews")

app.include_router(generate_router)

@app.get("/")
async def root():
    return {"status": "healthy", "service": settings.PROJECT_NAME}
