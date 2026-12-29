"""Shared pytest fixtures."""

import pytest

from app import app, items


@pytest.fixture
def client():
    """Give each test a test client and empty data."""
    app.config.update(TESTING=True)
    items.clear()

    with app.test_client() as test_client:
        yield test_client