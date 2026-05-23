from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    GEMINI_API_KEY: str
    NETLIFY_AUTH_TOKEN: str = ""
    PROJECT_NAME: str = "WhatsApp AI Website Generator"
    VERSION: str = "1.0.0"

    class Config:
        env_file = ".env"

settings = Settings()
