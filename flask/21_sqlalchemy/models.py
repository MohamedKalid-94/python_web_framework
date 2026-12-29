"""Database models for Module 21."""

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """Parent class for all models."""


db = SQLAlchemy(model_class=Base)


class Student(db.Model):
    """One row in the student table."""

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    course: Mapped[str] = mapped_column(String(50))
    completed: Mapped[bool] = mapped_column(default=False)