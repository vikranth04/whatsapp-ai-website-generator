import os
from jinja2 import Environment, FileSystemLoader
from app.utils.logger import logger

TEMPLATE_DIR = "templates"

def get_template_env() -> Environment:
    """Initializes and returns the Jinja2 template environment."""
    if not os.path.exists(TEMPLATE_DIR):
        os.makedirs(TEMPLATE_DIR)
        logger.warning(f"Template directory '{TEMPLATE_DIR}' created. Please add templates.")
        
    return Environment(
        loader=FileSystemLoader(TEMPLATE_DIR),
        autoescape=True,
        trim_blocks=True,
        lstrip_blocks=True
    )

def render_template(template_name: str, context: dict) -> str:
    """Renders a specific Jinja2 template with the provided context."""
    try:
        env = get_template_env()
        template = env.get_template(template_name)
        return template.render(**context)
    except Exception as e:
        logger.error(f"Failed to render template {template_name}: {str(e)}")
        raise
