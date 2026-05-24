from pydantic import BaseModel, Field
from typing import List, Optional

class WebsiteContent(BaseModel):
    hero_heading: str
    hero_description: str
    cta_text: str
    about_text: str

class WebsiteRequirements(BaseModel):
    website_type: str
    business_name: str
    theme: str
    colors: List[str]
    sections: List[str]
    features: List[str]
    seo_keywords: List[str]
    animations: List[str]
    content: WebsiteContent

class GenerateSiteRequest(BaseModel):
    prompt: str

class GenerateSiteResponse(BaseModel):
    status: str
    generated_site: str
    website_type: str
    live_url: str
