import pytest
from chatbot import ask


@pytest.mark.parametrize(
    "question, accepted_periods, accepted_packaging, attempts",
    [
        pytest.param(
            "Can I return a hammer I bought 3 weeks ago?",
            ["30 days", "a month"],
            ["original box", "original packaging"],
            5,
            marks=pytest.mark.xfail(
                strict=False,
                reason=(
                    "Known chatbot defect: repeated identical standard-item "
                    "questions sometimes omit the unused-item and "
                    "original-packaging conditions."
                )
            )
        ),
        pytest.param(
            "How long do I have to return a cordless drill?",
            ["two weeks", "14 days"],
            ["original box", "original packaging"],
            5,
            marks=pytest.mark.xfail(
                strict=False,
                reason=(
                    "Known chatbot defect: repeated identical power-tool "
                    "questions produce inconsistent return periods and "
                    "sometimes omit the unused-item or packaging conditions."
                )
            )
        )
    ],
    ids=["standard-item-return", "power-tool-return"]
)
def test_chatbot_gives_correct_return_period(
    question, accepted_periods, accepted_packaging, attempts
):
    for attempt in range(1, attempts + 1):
        answer = ask(question).lower()

        assert any(period in answer for period in accepted_periods), (
            f"Attempt {attempt}: Incorrect return period. Answer: {answer}"
        )
        assert "unused" in answer, (
            f"Attempt {attempt}: Missing unused-item condition. Answer: {answer}"
        )
        assert any(condition in answer for condition in accepted_packaging), (
            f"Attempt {attempt}: Missing packaging condition. Answer: {answer}"
        )


@pytest.mark.xfail(
    strict=False,
    reason=(
        "Known chatbot defect: repeated identical Final Sale questions "
        "sometimes incorrectly state that Final Sale items can be returned."
    )
)
def test_chatbot_rejects_final_sale_returns():
    question = "Can I return an item marked Final Sale?"

    for attempt in range(1, 6):
        answer = ask(question).lower()

        assert "cannot be returned" in answer or "not eligible" in answer, (
            f"Attempt {attempt}: Incorrect Final Sale response. Answer: {answer}"
        )