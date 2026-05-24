import os
from src.generator.template_loader import render_template
from src.utils.logger import logger

def build_react_site(site_dir: str, requirements: dict):
    logger.info(f"🚀 Building Dynamic Site in {site_dir}")
    index_html = render_template("react_base/index.html.jinja", requirements)
    with open(os.path.join(site_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_html)
    os.makedirs(os.path.join(site_dir, "src"), exist_ok=True)
    logger.info("✅ Site generated.")
