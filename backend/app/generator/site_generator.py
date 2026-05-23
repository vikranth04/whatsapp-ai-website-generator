from app.storage.json_store import save_site_data
from app.generator.react_builder import build_react_site
from app.utils.logger import logger

def generate_complete_site(requirements) -> str:
    """
    Orchestrates the entire site generation process:
    1. Saves the extracted JSON data
    2. Builds the React site structure
    """
    logger.info(f"Starting site generation for: {requirements.business_name}")
    
    # 1. Save data and create base directory
    site_dir = save_site_data(requirements.business_name, requirements.model_dump())
    
    # 2. Build the React project inside the directory
    build_react_site(site_dir, requirements.model_dump())
    
    logger.info(f"Complete site generation finished at: {site_dir}")
    return site_dir
