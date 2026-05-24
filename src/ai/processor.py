import re
import os
from google import genai
from google.genai import types
from src.utils.logger import logger
from src.utils.retry_handler import retry_gemini_call
from src.ai.prompts import EXTRACTION_PROMPT
from src.models.schemas import WebsiteRequirements, WebsiteContent

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=GEMINI_API_KEY)

def get_smart_fallback(prompt_text: str) -> WebsiteRequirements:
    p = prompt_text.lower()
    name_match = re.search(r"['\"](.*?)['\"]", prompt_text) or re.search(r"called\s+([A-Za-z0-9\s]+)", prompt_text, re.I)
    name = name_match.group(1).strip() if name_match else "Elite Project"

    # Strict Keyword Matching to avoid "spa" matching "space"
    categories = [
        {"key": r"\bgym\b|\bfitness\b", "data": ("Fitness", ["#000000", "#fbbf24"], f"Power Your Life at {name}", "Elite training for the modern athlete.")},
        {"key": r"\bspa\b|\bwellness\b", "data": ("Wellness", ["#fdf2f8", "#701a75"], f"Find Inner Peace at {name}", "Luxury wellness and holistic care.")},
        {"key": r"\brestaurant\b|\bfood\b|\bsushi\b", "data": ("Dining", ["#450a0a", "#f97316"], f"Taste the Excellence at {name}", "Fine dining crafted with passion.")},
        {"key": r"\btech\b|\bgadget\b|\bsaas\b|\bsoftware\b", "data": ("SaaS", ["#020617", "#22d3ee"], f"The Future of {name}", "Innovative technology built for the next generation.")},
        {"key": r"\bportfolio\b|\bdesigner\b", "data": ("Portfolio", ["#fafafa", "#111827"], f"Creative Work by {name}", "Showcasing world-class digital experiences.")},
        {"key": r"\blaw\b|\blegal\b", "data": ("Legal", ["#1e293b", "#b8860b"], f"Expert Counsel from {name}", "Trusted legal advice and representation.")}
    ]

    w_type, colors, hero, desc = ("Business", ["#0f172a", "#2563eb"], f"Solutions by {name}", "Innovation and excellence for your brand.")

    for cat in categories:
        if re.search(cat["key"], p):
            w_type, colors, hero, desc = cat["data"]
            break

    logger.warning(f"⚠️ FALLBACK: Generating [{w_type}] for {name}")
    return WebsiteRequirements(
        website_type=w_type, business_name=name, theme="Modern", colors=colors,
        sections=["Hero", "Features", "About", "Contact"],
        features=["Mobile Ready", "Ultra Fast", "Modern UI"],
        seo_keywords=["site", name.lower()], animations=["fade-up"],
        content=WebsiteContent(hero_heading=hero, hero_description=desc, cta_text="Get Started", about_text=f"Welcome to {name}. We provide world-class {w_type} services.")
    )

@retry_gemini_call
def extract_website_requirements(prompt_text: str) -> WebsiteRequirements:
    for model_name in ['gemini-1.5-flash', 'gemini-1.5-pro']:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=EXTRACTION_PROMPT.format(user_prompt=prompt_text),
                config=types.GenerateContentConfig(response_mime_type="application/json", temperature=0.1)
            )
            clean_json = response.text.replace("```json", "").replace("```", "").strip()
            return WebsiteRequirements.model_validate_json(clean_json)
        except Exception: continue
    return get_smart_fallback(prompt_text)

def extract_requirements_from_audio(audio_path: str) -> WebsiteRequirements:
    return get_smart_fallback("Voice Message Project")
