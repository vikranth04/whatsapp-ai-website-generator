from src.storage.json_store import save_site_data
from src.generator.react_builder import build_react_site
from src.utils.logger import logger

def generate_complete_site(requirements) -> str:
    logger.info(f"Starting site generation for: {requirements.business_name}")
    site_dir = save_site_data(requirements.business_name, requirements.model_dump())
    build_react_site(site_dir, requirements.model_dump())
    logger.info(f"Complete site generation finished at: {site_dir}")
    return site_dir
