import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    OPENAI_API_KEY    = os.getenv("OPENAI_API_KEY")
    VOYAGE_API_KEY    = os.getenv("VOYAGE_API_KEY")
    DATABASE_URL      = os.getenv("DATABASE_URL")
    LLM_PROVIDER      = os.getenv("LLM_PROVIDER", "anthropic")
    LLM_FALLBACK      = os.getenv("LLM_FALLBACK", "openai")

config = Config()