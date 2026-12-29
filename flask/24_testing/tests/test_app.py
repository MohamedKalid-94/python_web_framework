"""Tests for Module 24."""

import pytest


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Testing with Flask" in response.data


def test_list_starts_empty(client):
    response = client.get("/items")

    assert response.get_json() == {"items": []}


def test_add_item(client):
    response = client.post("/items", json={"name": "Pen"})

    assert response.status_code == 201
    assert response.get_json() == {"id": 1, "name": "Pen"}


@pytest.mark.parametrize(
    "payload",
    [{}, {"name": ""}, {"name": "   "}, {"name": 5}],
)
def test_rejects_bad_input(client, payload):
    response = client.post("/items", json=payload)

    assert response.status_code == 400


def test_missing_item(client):
    response = client.get("/items/99")

    assert response.status_code == 404