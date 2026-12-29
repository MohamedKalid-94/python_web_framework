"""Database models for Module 23."""

from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from werkzeug.security import check_password_hash, generate_password_hash


class Base(DeclarativeBase):
    """Parent class for all models."""


db = SQLAlchemy(model_class=Base)


class User(UserMixin, db.Model):
    """A registered user."""

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True)
    password_hash: Mapped[str] = mapped_column(String(256))

    def set_password(self, password):
        """Store a hash, never the password itself."""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Compare a password with the stored hash."""
        return check_password_hash(self.password_hash, password)