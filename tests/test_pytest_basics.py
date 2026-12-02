import pytest

def test_addition():
    result = 2 + 3
    assert result == 5

def test_string_checks():
    name = "Pinkie"

    assert name == "Pinkie"
    assert name != "Jackson"
    assert len(name) == 6
    assert "P" in name

@pytest.mark.parametrize(
    "number, expected",
    [
        (2, 4),
        (3, 9),
        (4, 16),
        (5, 25),
    ]
)
def test_square(number, expected):
    assert number ** 2 == expected