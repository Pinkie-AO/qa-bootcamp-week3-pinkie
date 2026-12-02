import requests


BASE_URL = "https://api.practicesoftwaretesting.com/products"


def test_get_products_status_code():
    response = requests.get(BASE_URL, timeout=10)

    assert response.status_code == 200


def test_get_products_total():
    response = requests.get(BASE_URL, timeout=10)

    data = response.json()

    assert "total" in data
    assert data["total"] > 0