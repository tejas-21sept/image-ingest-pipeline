# app/config.py

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """
    Manages application settings and configuration.

    Loads configuration from a .env file and provides type-hinted access
    to these settings.
    """
    PROJECT_NAME: str = "Default Project Name"
    API_V1_STR: str = "/api/v1"

    # Pydantic-Settings configuration
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
    )

# Create a single, importable instance of the settings
settings = Settings()


