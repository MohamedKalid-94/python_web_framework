"""Logging setup for Module 25."""

import os
from logging.config import dictConfig
from pathlib import Path

LOG_DIR = Path(__file__).parent / "logs"


def setup_logging():
    """Write logs to the terminal and to a rotating file."""
    LOG_DIR.mkdir(exist_ok=True)

    dictConfig({
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "standard": {
                "format": "%(asctime)s %(levelname)s %(name)s: %(message)s"
            }
        },
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "formatter": "standard",
            },
            "file": {
                "class": "logging.handlers.RotatingFileHandler",
                "formatter": "standard",
                "filename": str(LOG_DIR / "app.log"),
                "maxBytes": 1_000_000,  # about 1 MB per file
                "backupCount": 3,  # keep three old files
                "encoding": "utf-8",
            },
        },
        "root": {
            "level": os.getenv("LOG_LEVEL", "INFO"),
            "handlers": ["console", "file"],
        },
    })