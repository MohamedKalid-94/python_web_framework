
"""
=========================================================
Module 17: Flask Extensions
File: extensions.py
Purpose: Initialize reusable extension objects
=========================================================
"""

from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_mail import Mail
from flask_cors import CORS
from flask_wtf.csrf import CSRFProtect

# Database
db = SQLAlchemy()
# Authentication
login_manager = LoginManager()
# Database migrations
migrate = Migrate()
# Email
mail = Mail()
# Cross-Origin Resource Sharing
cors = CORS()
# CSRF Protection
csrf = CSRFProtect()