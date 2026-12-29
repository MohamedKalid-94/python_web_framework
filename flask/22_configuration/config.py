"""Module 22: settings for each environment."""

import os
import secrets
from pathlib import Path

from dotenv import load_dotenv

# Load .env first. Variables already set in the shell take priority.
load_dotenv(Path(__file__).parent / ".env")


class Config:
    """Settings shared by all environments."""

    APP_NAME = os.getenv("APP_NAME", "Flask Config Demo")
    SECRET_KEY = os.getenv("SECRET_KEY")
    DEBUG = False


class DevelopmentConfig(Config):
    """Settings for your own computer."""

    DEBUG = True
    # A random key is acceptable for local practice.
    SECRET_KEY = Config.SECRET_KEY or secrets.token_hex(32)


class ProductionConfig(Config):
    """Settings for a live server."""


CONFIGS = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
}


def get_config():
    """Pick the settings class named by APP_ENV."""
    name = os.getenv("APP_ENV", "development")

    if name not in CONFIGS:
        raise RuntimeError(f"Unknown APP_ENV: {name}")

    config = CONFIGS[name]

    # Fail at startup, not later when a user logs in.
    if not config.SECRET_KEY:
        raise RuntimeError("SECRET_KEY is required.")

    return config