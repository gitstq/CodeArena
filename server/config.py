"""Configuration module for CodeArena.

All settings are loaded from environment variables with sensible defaults.
No hardcoded secrets are present in this module.
"""

import os
from typing import Dict, List


class Settings:
    """Application settings loaded from environment variables."""

    # Application
    APP_NAME: str = "CodeArena"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "A lightweight interactive coding challenge platform with AI code mentor"
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"

    # Server
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8080"))

    # Database
    DATABASE_PATH: str = os.getenv("DATABASE_PATH", "codearena.db")

    # Supported languages for code execution
    SUPPORTED_LANGUAGES: List[str] = ["python", "javascript", "go", "rust"]

    # Language file extensions mapping
    LANGUAGE_EXTENSIONS: Dict[str, str] = {
        "python": ".py",
        "javascript": ".js",
        "go": ".go",
        "rust": ".rs",
    }

    # Language runtime commands
    LANGUAGE_RUN_COMMANDS: Dict[str, List[str]] = {
        "python": ["python3", "-c"],
        "javascript": ["node", "-e"],
        "go": ["go", "run"],
        "rust": ["rustc", "-o"],
    }

    # Code execution settings
    EXECUTION_TIMEOUT: int = int(os.getenv("EXECUTION_TIMEOUT", "10"))  # seconds
    MAX_OUTPUT_LENGTH: int = 65536  # Maximum stdout/stderr capture size (64KB)
    MAX_CODE_LENGTH: int = 65536  # Maximum code length (64KB)

    # AI Settings (optional)
    AI_API_KEY: str = os.getenv("AI_API_KEY", "")
    AI_API_BASE_URL: str = os.getenv("AI_API_BASE_URL", "https://api.openai.com/v1")
    AI_MODEL: str = os.getenv("AI_MODEL", "gpt-3.5-turbo")
    AI_ENABLED: bool = bool(os.getenv("AI_API_KEY", ""))

    # CORS settings
    CORS_ORIGINS: List[str] = ["*"]

    # Static files
    STATIC_DIR: str = os.path.join(os.path.dirname(os.path.dirname(__file__)), "web")

    @classmethod
    def get_settings(cls) -> "Settings":
        """Return the settings singleton instance.

        Returns:
            Settings: The current settings instance.
        """
        return cls()


# Global settings instance
settings = Settings.get_settings()
