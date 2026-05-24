from fastapi import APIRouter, HTTPException, UploadFile, File
from src.models.schemas import GenerateSiteRequest, GenerateSiteResponse
from src.ai.processor import extract_website_requirements, extract_requirements_from_audio
from src.generator.site_generator import generate_complete_site
from src.deployment.netlify import deploy_to_netlify
from src.utils.logger import logger
import os
import shutil

router = APIRouter(prefix="/api")

@router.post("/generate-site", response_model=GenerateSiteResponse)
async def generate_site(request: GenerateSiteRequest):
    try:
        reqs = extract_website_requirements(request.prompt)
        site_path = generate_complete_site(reqs)
        site_folder = os.path.basename(site_path)
        live_url = deploy_to_netlify(site_path)
        return GenerateSiteResponse(
            status="success", generated_site=site_path,
            website_type=reqs.website_type,
            live_url=live_url if live_url else f"http://127.0.0.1:8000/previews/{site_folder}/index.html"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/generate-site-audio", response_model=GenerateSiteResponse)
async def generate_site_audio(audio_file: UploadFile = File(...)):
    temp_path = f"temp_{audio_file.filename}"
    try:
        with open(temp_path, "wb") as b: shutil.copyfileobj(audio_file.file, b)
        reqs = extract_requirements_from_audio(temp_path)
        os.remove(temp_path)
        site_path = generate_complete_site(reqs)
        site_folder = os.path.basename(site_path)
        live_url = deploy_to_netlify(site_path)
        return GenerateSiteResponse(
            status="success", generated_site=site_path,
            website_type=reqs.website_type,
            live_url=live_url if live_url else f"http://127.0.0.1:8000/previews/{site_folder}/index.html"
        )
    except Exception as e:
        if os.path.exists(temp_path): os.remove(temp_path)
        raise HTTPException(status_code=500, detail=str(e))
