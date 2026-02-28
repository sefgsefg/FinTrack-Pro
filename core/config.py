import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "FinTrack Pro API"
    MONGODB_URL: str = os.getenv("MONGODB_URL", "mongodb://root:password@localhost:27018")
    DATABASE_NAME: str = "fintrack"
    
    SECRET_KEY: str = os.getenv("SECRET_KEY", "a_very_secret_key_for_development_only")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"

settings = Settings()
