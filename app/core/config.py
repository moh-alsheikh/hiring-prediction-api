# from pydantic import BaseSettings
from pydantic_settings import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    # Project info
    PROJECT_NAME: str = "Hiring Prediction API"
    VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # add these missing ones
    ENABLE_METRICS: bool = False
    METRICS_PORT: int = 8000

    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    ALLOWED_HOSTS: List[str] = ["*"]
    
    # Model
    MODEL_PATH: str = "data/models/hiring_model.pkl"
    SCALER_PATH: str = "data/models/scaler.pkl"
    METADATA_PATH: str = "data/models/model_metadata.json"
    
    # Security
    SECRET_KEY: str = "your-secret-key"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Rate limiting
    RATE_LIMIT_PER_MINUTE: int = 60
    
    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "logs/app.log"
    
    # Database (if needed)
    DATABASE_URL: str = "sqlite:///./app.db"
    
    class Config:
        env_file = ".env"
        case_sensitive = True
        extra = "ignore" 

settings = Settings()