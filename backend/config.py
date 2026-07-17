import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    AI_API_URL: str = os.getenv("AI_API_URL", "https://api.deepseek.com/v1")
    AI_API_KEY: str = os.getenv("AI_API_KEY", "")
    AI_MODEL: str = os.getenv("AI_MODEL", "deepseek-chat")
    AI_TEMPERATURE: float = float(os.getenv("AI_TEMPERATURE", "0.3"))
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))


settings = Settings()
