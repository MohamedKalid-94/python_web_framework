
"""
=========================================================
Module 19: Flask-WTF
Project: ITJobRadar Candidate Portal
File: forms.py
=========================================================
"""

from flask_wtf import FlaskForm

from wtforms import (
    StringField,
    PasswordField,
    EmailField,
    TextAreaField,
    SelectField,
    RadioField,
    BooleanField,
    IntegerField,
    SubmitField
)

from wtforms.validators import (
    DataRequired,
    InputRequired,
    Email,
    Length,
    EqualTo,
    NumberRange,
    ValidationError
)


# =======================================================
# Custom Username Validator
# =======================================================

def validate_username(form, field):

    username = field.data.strip()

    if username.lower() in ["admin", "root", "administrator"]:

        raise ValidationError(
            "This username is not available."
        )


# =======================================================
# Registration Form
# =======================================================

class RegistrationForm(FlaskForm):

    username = StringField(
        "Username",
        validators=[
            DataRequired(),
            Length(min=3, max=30),
            validate_username
        ]
    )

    email = EmailField(
        "Email Address",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(
                min=8,
                message="Password must contain at least 8 characters."
            )
        ]
    )

    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo(
                "password",
                message="Passwords must match."
            )
        ]
    )

    submit = SubmitField("Create Account")


# =======================================================
# Job Application Form
# =======================================================

class JobApplicationForm(FlaskForm):

    full_name = StringField(
        "Full Name",
        validators=[
            DataRequired(),
            Length(min=3, max=100)
        ]
    )

    email = EmailField(
        "Email Address",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    phone = StringField(
        "Phone Number",
        validators=[
            DataRequired(),
            Length(min=10, max=15)
        ]
    )

    job_role = SelectField(
        "Preferred Job Role",
        choices=[
            ("python", "Python Developer"),
            ("django", "Django Developer"),
            ("backend", "Backend Developer"),
            ("data", "Data Analyst"),
            ("ai", "Applied AI Engineer")
        ],
        validators=[
            DataRequired()
        ]
    )

    experience_type = RadioField(
        "Experience Type",
        choices=[
            ("fresher", "Fresher"),
            ("experienced", "Experienced")
        ],
        validators=[
            DataRequired()
        ]
    )

    experience_years = IntegerField(
        "Years of Experience",
        validators=[
            InputRequired(),
            NumberRange(min=0, max=50)
        ]
    )

    skills = TextAreaField(
        "Technical Skills",
        validators=[
            DataRequired(),
            Length(min=3, max=500)
        ]
    )

    agree = BooleanField(
        "I confirm that the information provided is accurate."
    )

    submit = SubmitField("Submit Application")

    def validate_agree(form, field):

        if not field.data:

            raise ValidationError(
                "You must confirm your information before submitting."
            )


# =======================================================
# Contact Form
# =======================================================

class ContactForm(FlaskForm):

    name = StringField(
        "Name",
        validators=[
            DataRequired(),
            Length(min=3, max=100)
        ]
    )

    email = EmailField(
        "Email",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    message = TextAreaField(
        "Message",
        validators=[
            DataRequired(),
            Length(min=10, max=1000)
        ]
    )

    submit = SubmitField("Send Message")


# =======================================================
# Login Form
# =======================================================

class LoginForm(FlaskForm):

    email = EmailField(
        "Email",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired()
        ]
    )

    submit = SubmitField("Login")
