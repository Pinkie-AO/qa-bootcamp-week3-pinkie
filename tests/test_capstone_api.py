import requests
import pytest


BASE_URL = "https://api.practicesoftwaretesting.com"


def get_valid_product_id():
    """Get a valid product ID from the products API."""
    response = requests.get(
        f"{BASE_URL}/products",
        timeout=10
    )

    assert response.status_code == 200

    products = response.json()["data"]

    assert len(products) > 0

    return products[0]["id"]


@pytest.mark.parametrize("quantity", [1, 2])
def test_add_product_to_cart(cart, quantity):
    """Verify that a product can be added to a cart."""
    product_id = get_valid_product_id()

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": product_id,
            "quantity": quantity
        },
        timeout=10
    )

    assert response.status_code == 200


def test_cart_contains_added_product_and_quantity(cart):
    """Verify that the cart stores the correct product and quantity."""
    product_id = get_valid_product_id()
    quantity = 2

    add_response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": product_id,
            "quantity": quantity
        },
        timeout=10
    )

    assert add_response.status_code == 200

    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )

    assert cart_response.status_code == 200

    cart_data = cart_response.json()

    matching_items = [
        item for item in cart_data["cart_items"]
        if item["product_id"] == product_id
    ]

    assert len(matching_items) == 1
    assert matching_items[0]["quantity"] == quantity
