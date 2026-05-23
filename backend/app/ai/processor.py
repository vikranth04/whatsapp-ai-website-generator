import re
from google import genai
from google.genai import types
from app.config.settings import settings
from app.models.schemas import WebsiteRequirements, WebsiteContent
from app.ai.prompts import EXTRACTION_PROMPT
from app.utils.logger import logger
from app.utils.retry_handler import retry_gemini_call

client = genai.Client(api_key=settings.GEMINI_API_KEY)

# Confirmed working models for Google AI SDK
MODELS_TO_TRY = ['gemini-pro-latest', 'gemini-flash-latest', 'gemini-2.0-flash']

def get_smart_fallback(prompt_text: str) -> WebsiteRequirements:
    """Extracts business name and creates a high-quality dynamic fallback."""
    # Try to find a name inside quotes or after "called" or "for"
    name_match = re.search(r"['\"](.*?)['\"]", prompt_text) or \
                 re.search(r"called\s+([A-Za-z0-9\s]+)", prompt_text, re.I) or \
                 re.search(r"for\s+([A-Za-z0-9\s]+)", prompt_text, re.I)
    
    business_name = name_match.group(1).strip() if name_match else "New Business"
    if len(business_name) > 30: business_name = "New Business"

    # Detect type from prompt
    w_type = "Business"
    if "restaurant" in prompt_text.lower(): w_type = "Restaurant"
    elif "portfolio" in prompt_text.lower(): w_type = "Portfolio"
    elif "store" in prompt_text.lower() or "shop" in prompt_text.lower(): w_type = "E-Commerce"

    logger.warning(f"⚠️ AI Models Busy. Using Dynamic Fallback for: {business_name}")

    return WebsiteRequirements(
        website_type=w_type,
        business_name=business_name,
        theme="Professional",
        colors=["#0f172a", "#2563eb"],
        sections=["Hero", "Services", "About", "Contact"],
        features=["Fast & Secure", "Modern Interface", "Mobile Ready"],
        seo_keywords=["website", business_name.lower()],
        animations=["fade-up"],
        content=WebsiteContent(
            hero_heading=f"Premium Solutions by {business_name}",
            hero_description=f"We bring innovation and quality to every project. Join us as we build the future of {w_type.lower()} services together.",
            cta_text="Get Started Now",
            about_text=f"{business_name} was established with a focus on delivering world-class results. Our team combines expertise with creativity to meet your specific needs."
        )
    )

@retry_gemini_call
def extract_website_requirements(prompt_text: str) -> WebsiteRequirements:
    logger.info(f"🚀 AI EXTRACTION START: {prompt_text[:40]}...")

    last_error = None
    for model_name in MODELS_TO_TRY:
        try:
            logger.info(f"Trying Model: {model_name}")
            response = client.models.generate_content(
                model=model_name,
                contents=EXTRACTION_PROMPT.format(user_prompt=prompt_text),
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=WebsiteRequirements,
                    temperature=0.1
                )
            )
            data = WebsiteRequirements.model_validate_json(response.text)
            logger.info(f"✅ AI EXTRACTION SUCCESS: {data.business_name} (Using {model_name})")
            return data
        except Exception as e:
            last_error = e
            logger.warning(f"⚠️ {model_name} failed: {str(e)[:100]}")
            continue

    return get_smart_fallback(prompt_text)

def extract_requirements_from_audio(audio_path: str) -> WebsiteRequirements:
    try:
        with open(audio_path, 'rb') as f:
            audio_bytes = f.read()

        # Audio usually requires Flash models
        response = client.models.generate_content(
            model='gemini-2.0-flash',
            contents=[
                EXTRACTION_PROMPT.format(user_prompt="[Audio describing a business]"),
                types.Part.from_bytes(data=audio_bytes, mime_type='audio/ogg')
            ],
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=WebsiteRequirements,
                temperature=0.1
            )
        )
        return WebsiteRequirements.model_validate_json(response.text)
    except Exception as e:
        logger.warning(f"🎙️ Audio AI failed, using fallback: {str(e)}")
        return get_smart_fallback("Audio Generated Project")
