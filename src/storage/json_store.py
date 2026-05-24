import json
import os
import re
from datetime import datetime
from src.utils.logger import logger

STORAGE_DIR = "generated_sites"

def save_site_data(business_name: str, data: dict) -> str:
    if not os.path.exists(STORAGE_DIR): os.makedirs(STORAGE_DIR)
    # Add random suffix to bypass browser cache
    import random
    suffix = str(random.randint(1000, 9999))
    safe_name = re.sub(r'[^a-z0-9]+', '-', business_name.lower()).strip('-')
    site_dir = os.path.join(STORAGE_DIR, f"{safe_name}-{suffix}")
    if not os.path.exists(site_dir): os.makedirs(site_dir)
    file_path = os.path.join(site_dir, "metadata.json")
    data["generated_at"] = datetime.utcnow().isoformat()
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    return site_dir
