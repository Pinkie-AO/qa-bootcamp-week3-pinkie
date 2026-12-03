import pytest
from chatbot import ask


@pytest.mark.parametrize(
    "question, accepted_periods, accepted_packaging",
    [
        (
            "Can I return a hammer I bought 3 weeks ago?",
            ["30 days", "a month"],
            ["original box", "original packaging"]
        ),
        (
            "How long do I have to return a cordless drill?",
            ["two weeks", "14 days"],
            ["original box", "original packaging"]
        )
    ],
    ids=["standard-item-return", "power-tool-return"]
)
def test_chatbot_gives_correct_return_period(
    question, accepted_periods, accepted_packaging
):
    """Check the return period and packaging conditions."""
    answer = ask(question).lower()

    assert any(period in answer for period in accepted_periods), (
        f"Expected a valid return period from {accepted_periods}. "
        f"Chatbot response: {answer}"
    )

    assert "unused" in answer, (
        f"The unused-item condition was missing. Chatbot response: {answer}"
    )

    assert any(condition in answer for condition in accepted_packaging), (
        f"Expected an original packaging condition. Chatbot response: {answer}"
    )


def test_chatbot_rejects_final_sale_returns():
    """Check that Final Sale items are correctly identified as non-returnable."""
    question = "Can I return an item marked Final Sale?"

    answer = ask(question).lower()

    assert "cannot be returned" in answer or "not eligible" in answer, (
        f"The chatbot did not correctly reject the Final Sale return. "
        f"Response: {answer}"
    )

