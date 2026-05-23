from pydantic import BaseModel, Field
from typing import List

class WebsiteContent(BaseModel):
    hero_heading: str = Field(description="Hero section heading")
    hero_description: str = Field(description="Hero description")
    cta_text: str = Field(description="Call to action button text")
    about_text: str = Field(description="About section text")

class WebsiteRequirements(BaseModel):
    website_type: str = Field(description="Must be one of: restaurant, portfolio, ecommerce, saas")
    business_name: str = Field(description="Name of the business")
    theme: str = Field(description="Style or theme description")
    colors: List[str] = Field(description="Exact 2 hex color codes")
    sections: List[str] = Field(description="List of sections to include")
    features: List[str] = Field(description="Key features of the business")
    seo_keywords: List[str] = Field(description="List of SEO keywords")
    animations: List[str] = Field(description="CSS animations to include")
    content: WebsiteContent

class GenerateSiteRequest(BaseModel):
    prompt: str

class GenerateSiteResponse(BaseModel):
    status: str
    generated_site: str
    website_type: str
    local_url: str = ""
    live_url: str = ""
