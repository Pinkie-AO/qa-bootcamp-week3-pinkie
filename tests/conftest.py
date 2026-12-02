import sqlite3
import pytest
import requests


BASE_URL = "https://api.practicesoftwaretesting.com"


@pytest.fixture
def cart():
    # Setup: create a new cart
    response = requests.post(
        f"{BASE_URL}/carts",
        timeout=10
    )

    assert response.status_code == 201

    cart_id = response.json()["id"]

    # Give the cart ID to the test
    try:
        yield cart_id

    finally:
        # Teardown: delete the cart
        delete_response = requests.delete(
            f"{BASE_URL}/carts/{cart_id}",
            timeout=10
        )

        assert delete_response.status_code == 204


@pytest.fixture
def db():
    connection = sqlite3.connect("data/shop.db")

    try:
        yield connection
    finally:
        connection.close()