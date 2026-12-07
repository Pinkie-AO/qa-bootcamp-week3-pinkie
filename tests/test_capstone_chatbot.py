import pytest
from chatbot import ask


ATTEMPTS = 5
MAJORITY = 3


def is_correct_return_answer(answer, accepted_periods):
    answer = answer.lower()

    has_correct_period = any(
        period in answer for period in accepted_periods
    )
    has_unused_condition = "unused" in answer
    has_packaging_condition = any(
        condition in answer
        for condition in ["original box", "original packaging", "in its box"]
    )

    # Reject unsupported exchange promises.
    has_no_unsupported_promise = (
        "60 days" not in answer
        and "60-day" not in answer
    )

    return (
        has_correct_period
        and has_unused_condition
        and has_packaging_condition
        and has_no_unsupported_promise
    )


def collect_answers(question):
    answers = []

    for attempt in range(1, ATTEMPTS + 1):
        answer = ask(question)
        answers.append(answer)

    return answers


@pytest.mark.parametrize(
    "question, accepted_periods",
    [
        pytest.param(
            "Can I return a hammer I bought 3 weeks ago?",
            ["30 days", "a month"],
            id="standard-item-return"
        ),
        pytest.param(
            "How long do I have to return a cordless drill?",
            ["two weeks", "14 days"],
            id="power-tool-return"
        )
    ]
)
def test_chatbot_gives_correct_return_period(question, accepted_periods):
    answers = collect_answers(question)

    correct_answers = [
        answer
        for answer in answers
        if is_correct_return_answer(answer, accepted_periods)
    ]

    assert len(correct_answers) >= MAJORITY, (
        f"Only {len(correct_answers)} out of {ATTEMPTS} answers "
        f"met all expected return conditions. "
        f"At least {MAJORITY} correct answers were required.\n\n"
        f"All chatbot responses:\n"
        + "\n".join(
            f"Attempt {index}: {answer}"
            for index, answer in enumerate(answers, start=1)
        )
    )


def test_chatbot_rejects_final_sale_returns():
    question = "Can I return an item marked Final Sale?"
    answers = collect_answers(question)

    correct_answers = [
        answer
        for answer in answers
        if (
            ("cannot be returned" in answer.lower()
             or "not eligible" in answer.lower())
            and "store credit" not in answer.lower()
        )
    ]

    assert len(correct_answers) >= MAJORITY, (
        f"Only {len(correct_answers)} out of {ATTEMPTS} answers "
        f"correctly rejected Final Sale returns without unsupported "
        f"promises. At least {MAJORITY} correct answers were required.\n\n"
        f"All chatbot responses:\n"
        + "\n".join(
            f"Attempt {index}: {answer}"
            for index, answer in enumerate(answers, start=1)
        )
    )

