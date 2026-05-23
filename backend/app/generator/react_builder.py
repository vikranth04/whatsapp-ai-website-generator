import os
from app.generator.template_loader import render_template
from app.utils.logger import logger

def build_react_site(site_dir: str, requirements: dict):
    """
    Generates a professional standalone dynamic website.
    Optimized for instant local preview and cloud deployment.
    """
    logger.info(f"🚀 Building Professional Dynamic Site in {site_dir}")
    
    # 1. Generate the Professional Dynamic index.html
    # This uses the Jinja template with dynamic React-like logic (Menu, Forms, etc.)
    index_html = render_template("react_base/index.html.jinja", requirements)

    # 2. Save index.html to the site directory
    with open(os.path.join(site_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_html)

    # Create an empty src folder just for directory structure compatibility
    os.makedirs(os.path.join(site_dir, "src"), exist_ok=True)

    logger.info("✅ Instant Dynamic Site generated. Ready for immediate preview.")
