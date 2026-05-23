import json
import os
from datetime import datetime
from app.utils.logger import logger

STORAGE_DIR = "generated_sites"

import re

def save_site_data(business_name: str, data: dict) -> str:
    """Saves the extracted site metadata to a JSON file."""
    if not os.path.exists(STORAGE_DIR):
        os.makedirs(STORAGE_DIR)
        
    # SLUGIFY: Remove special characters that break terminal commands (like &)
    safe_name = business_name.lower()
    safe_name = re.sub(r'[^a-z0-9]+', '-', safe_name).strip('-')

    site_dir = os.path.join(STORAGE_DIR, safe_name)
    
    if not os.path.exists(site_dir):
        os.makedirs(site_dir)
        
    file_path = os.path.join(site_dir, "metadata.json")
    
    data["generated_at"] = datetime.utcnow().isoformat()
    
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        logger.info(f"Saved metadata successfully to {file_path}")
        return site_dir
    except Exception as e:
        logger.error(f"Failed to save JSON data: {str(e)}")
        raise
