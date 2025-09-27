from pydantic_settings import BaseSettings
from typing import Optional
import os

class Settings(BaseSettings):
    # Database
    database_url: str = "sqlite:///./mavunoai.db"
    database_url_prod: Optional[str] = None
    
    # API Keys
    openweather_api_key: Optional[str] = None
    africastalking_api_key: Optional[str] = None
    africastalking_username: Optional[str] = None
    
    # JWT
    secret_key: str = "your-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # App Settings
    app_name: str = "MavunoAI"
    debug: bool = True
    version: str = "1.0.0"
    
    # External APIs
    weather_api_url: str = "https://api.openweathermap.org/data/2.5"
    market_api_url: str = "https://api.example.com/market"
    
    # USSD Settings
    ussd_code: str = "*123#"
    ussd_session_timeout: int = 300  # 5 minutes
    
    # AI Model Settings
    model_path: str = "./models"
    prediction_confidence_threshold: float = 0.7
    
    # Sync Settings
    sync_interval_minutes: int = 30
    max_offline_days: int = 7
    
    class Config:
        env_file = ".env"
        case_sensitive = False

# Global settings instance
settings = Settings()

