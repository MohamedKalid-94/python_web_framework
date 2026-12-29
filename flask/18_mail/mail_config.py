
"""
=========================================================
Module 18: Flask Mail
File: mail_config.py
Project: ITJobRadar Candidate Portal
=========================================================
"""

import os

from dotenv import load_dotenv

load_dotenv()

MAIL_SETTINGS = {
    "MAIL_SERVER": "smtp.gmail.com",
    "MAIL_PORT": 587,
    "MAIL_USE_TLS": True,
    "MAIL_USE_SSL": False,
    "MAIL_USERNAME": os.environ.get("MAIL_USERNAME"),
    "MAIL_PASSWORD": os.environ.get("MAIL_PASSWORD"),
    "MAIL_DEFAULT_SENDER": os.environ.get(
        "MAIL_DEFAULT_SENDER"
    ),
    "MAIL_MAX_EMAILS": None,
    "MAIL_ASCII_ATTACHMENTS": False
}

ADMIN_EMAIL = os.environ.get("ADMIN_EMAIL")
