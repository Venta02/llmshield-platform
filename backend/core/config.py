"""Configuration for LLMShield backend."""

import os
from pathlib import Path
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""
    
    # API
    API_V1_PREFIX: str = "/api/v1"
    PROJECT_NAME: str = "LLMShield"
    DEBUG: bool = True
    
    # Security
    SECRET_KEY: str = "change-this-in-production-use-random-secret"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24 hours
    
    # LLM
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-2.5-flash"
    
    # Database
    DATABASE_URL: str = "postgresql://admin:password@localhost:5432/llmshield"
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # Paths
    PROJECT_ROOT: Path = Path(__file__).parent.parent.parent
    REPORTS_DIR: Path = PROJECT_ROOT / "reports"
    
    class Config:
        env_file = ".env"
        case_sensitive = True
        extra = "ignore"


settings = Settings()
settings.REPORTS_DIR.mkdir(exist_ok=True)


def print_config():
    print("=" * 50)
    print(f"{settings.PROJECT_NAME} Configuration")
    print("=" * 50)
    print(f"Debug: {settings.DEBUG}")
    print(f"LLM Model: {settings.GEMINI_MODEL}")
    print(f"Database: {settings.DATABASE_URL[:30]}...")
    print(f"Redis: {settings.REDIS_URL}")
    print(f"Gemini Key: {'Loaded' if settings.GEMINI_API_KEY else 'Missing'}")
    print("=" * 50)


if __name__ == "__main__":
    print_config()
