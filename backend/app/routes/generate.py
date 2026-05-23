from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from app.models.schemas import GenerateSiteRequest, GenerateSiteResponse
from app.ai.processor import extract_website_requirements, extract_requirements_from_audio
from app.generator.site_generator import generate_complete_site
from app.deployment.netlify import deploy_to_netlify
from app.utils.logger import logger
import os
import shutil

router = APIRouter(prefix="/api")

@router.post("/generate-site", response_model=GenerateSiteResponse)
async def generate_site(request: GenerateSiteRequest):
    logger.info("Received site generation request.")
    try:
        # Step 1: Extract requirements using AI
        requirements = extract_website_requirements(request.prompt)
        
        # Step 2: Generate local files
        generated_site_path = generate_complete_site(requirements)

        # Step 3: Create the INSTANT Local URL (served by FastAPI)
        site_folder = os.path.basename(generated_site_path)
        local_url = f"http://127.0.0.1:8000/previews/{site_folder}/index.html"

        # Step 4: Create the Cloud URL (Netlify)
        logger.info(f"Publishing {site_folder} to Netlify...")
        live_url = deploy_to_netlify(generated_site_path)
        final_live_url = live_url if live_url else local_url

        return GenerateSiteResponse(
            status="success",
            generated_site=generated_site_path,
            website_type=requirements.website_type,
            local_url=local_url,
            live_url=final_live_url
        )
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/generate-site-audio", response_model=GenerateSiteResponse)
async def generate_site_audio(audio_file: UploadFile = File(...)):
    logger.info("Received audio site generation request.")
    temp_path = f"temp_{audio_file.filename}"
    try:
        # Save temp audio file
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(audio_file.file, buffer)

        # Step 1: Extract requirements from audio
        requirements = extract_requirements_from_audio(temp_path)

        # Cleanup temp file
        os.remove(temp_path)

        # Step 2: Generate files
        generated_site_path = generate_complete_site(requirements)

        # Step 3 & 4: URLs
        site_folder = os.path.basename(generated_site_path)
        local_url = f"http://127.0.0.1:8000/previews/{site_folder}/index.html"
        live_url = deploy_to_netlify(generated_site_path)
        final_live_url = live_url if live_url else local_url

        return GenerateSiteResponse(
            status="success",
            generated_site=generated_site_path,
            website_type=requirements.website_type,
            local_url=local_url,
            live_url=final_live_url
        )
    except Exception as e:
        if os.path.exists(temp_path): os.remove(temp_path)
        logger.error(f"Audio Generation Error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
