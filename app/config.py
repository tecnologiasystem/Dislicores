"""
Configuración de la aplicación - Dislicores API
"""
import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # API de Lula
    EXTERNAL_API_URL: str = os.getenv("EXTERNAL_API_URL", "https://api.lula.com")
    EXTERNAL_API_KEY: str = os.getenv("EXTERNAL_API_KEY", "")
    
    # Configuración de la aplicación
    APP_NAME: str = "Dislicores Communication API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    
    class Config:
        env_file = ".env"

settings = Settings()
