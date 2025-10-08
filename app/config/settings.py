"""
Application Settings and Configuration

This module handles all application configuration including environment variables,
default settings, and configuration validation.
"""

import os
from typing import Optional
from pathlib import Path
from pydantic import Field
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
# In Docker: /app/app/config/settings.py -> go up 2 levels to /app/
# In local: app/config/settings.py -> go up 2 levels to project root
BASE_DIR = Path(__file__).parent.parent.parent
env_file = BASE_DIR / ".env"
load_dotenv(env_file)

class AppConfig(BaseSettings):
    """Application configuration class."""
    
    # Application settings
    APP_NAME: str = Field(default="Standardize AI", env="APP_NAME")
    APP_VERSION: str = Field(default="1.0.0", env="APP_VERSION")
    APP_PORT: int = Field(default=9001, env="APP_PORT")
    APP_HOST: str = Field(default="0.0.0.0", env="APP_HOST")
    
    # Logging settings
    LOG_LEVEL: str = Field(default="INFO", env="LOG_LEVEL")
    LOG_FORMAT: str = Field(
        default="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        env="LOG_FORMAT"
    )
    
    # Development settings
    DEBUG: bool = Field(default=False, env="DEBUG")
    
    # API settings (required)
    API_BASE_URL: str = Field(env="API_BASE_URL")
    API_TIMEOUT: int = Field(default=30, env="API_TIMEOUT")
    SUPERWISE_AGENT_ID_1: str = Field(env="SUPERWISE_AGENT_ID_1")
    SUPERWISE_AGENT_ID_2: str = Field(env="SUPERWISE_AGENT_ID_2")
    
    # Security settings
    SESSION_TIMEOUT: int = Field(default=3600, env="SESSION_TIMEOUT")
    
    class Config:
        env_file = str(env_file)
        case_sensitive = True

# Global configuration instance
config = AppConfig() 

def get_config() -> AppConfig:
    """Get the application configuration instance."""
    return config