import pytest
from profile_validator import is_notified


@pytest.mark.parametrize(
    "user, expected",
    [
        (
            {"settings": {"notifications": True}},
            True
        ),
        (
            {"username": "jane"},
            False
        ),
        (
            {"settings": {}},
            False
        ),
        (
            {"settings": {"notifications": False}},
            False
        ),
    ]
)
def test_is_notified(user, expected):
    assert is_notified(user) is expected