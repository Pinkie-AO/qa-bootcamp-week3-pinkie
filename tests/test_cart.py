import requests


BASE_URL = "https://api.practicesoftwaretesting.com"
PRODUCT_ID = "01M8TZQFPMXH0TX3S75XFASX4K"


def test_add_product_to_cart(cart):
    print("Cart ID:", cart)

    # Add product to cart
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": PRODUCT_ID,
            "quantity": 1
        },
        timeout=10
    )

    assert response.status_code == 200

    # Retrieve cart contents
    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )

    assert cart_response.status_code == 200

    cart_data = cart_response.json()
    print("Cart response:", cart_data)

    # Confirm product is in the cart
    product_ids = [
        item["product_id"] for item in cart_data["cart_items"]
    ]

    assert PRODUCT_ID in product_ids   