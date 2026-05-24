import os
from jinja2 import Environment, FileSystemLoader
from src.utils.logger import logger

# Ensure we use an absolute path to the root templates folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEMPLATE_DIR = os.path.join(BASE_DIR, "templates")

def get_template_env() -> Environment:
    if not os.path.exists(TEMPLATE_DIR):
        os.makedirs(TEMPLATE_DIR)

    return Environment(
        loader=FileSystemLoader(TEMPLATE_DIR),
        autoescape=True,
        trim_blocks=True,
        lstrip_blocks=True
    )

def render_template(template_name: str, context: dict) -> str:
    try:
        env = get_template_env()
        template = env.get_template(template_name)
        return template.render(**context)
    except Exception as e:
        logger.error(f"❌ Template Error: {template_name} not found in {TEMPLATE_DIR}")
        raise
