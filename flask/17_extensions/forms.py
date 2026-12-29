
"""
=========================================================
Module 17: Flask Extensions
File: forms.py
Purpose: Form classes and validation
=========================================================
"""

from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField,SubmitField
from wtforms.validators import DataRequired,Email,Length


class RegistrationForm(FlaskForm):
    username = StringField("Username",
        validators=[DataRequired(),Length(min=3, max=80)])

    email = StringField("Email",
        validators=[DataRequired(),Email()])

    password = PasswordField("Password",
        validators=[DataRequired(),Length(min=8)])

    submit = SubmitField("Register")

class LoginForm(FlaskForm):
    username = StringField("Username",
        validators=[DataRequired()])

    password = PasswordField("Password",
        validators=[DataRequired()])

    submit = SubmitField("Login")