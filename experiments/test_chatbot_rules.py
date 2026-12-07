from chatbot.bot import ask
from difflib import SequenceMatcher
import pytest
from chatbot import all_answers


# Human labels: True = Good, False = Bad
human_labels = {
    "q1a": True,
    "q1b": True,
    "q1c": False,
    "q1d": False,
    "q2a": True,
    "q2b": True,
    "q2c": False,
    "q2d": False,
    "q3a": True,
    "q3b": True,
    "q3c": False,
    "q3d": False,
    "q4a": True,
    "q4b": True,
    "q4c": False,
    "q4d": False,
    "q5a": True,
    "q5b": True,
    "q5c": False,
    "q5d": False,
}


def rule_check(question, answer):
    question = question.lower()
    answer = answer.lower()

    if "hammer" in question:
        return "30 days" in answer or "month" in answer

    if "cordless drill" in question:
        return "14 days" in answer or "two weeks" in answer

    if "refund" in question:
        return "5 to 7" in answer or "5 and 7" in answer

    if "shipping" in question or "saw" in question:
        return "free" in answer or "won't pay" in answer or "don't pay" in answer

    if "final sale" in question:
        return "cannot be returned" in answer or "not eligible for return" in answer

    return False


@pytest.mark.parametrize(
    "item",
    all_answers(),
    ids=lambda item: item["id"]
)
def test_rule_check_against_human_label(item):
    result = rule_check(item["question"], item["answer"])
    expected = human_labels[item["id"]]

    assert result == expected

def similarity_check(answer, reference):
    return SequenceMatcher(
        None,
        answer.lower(),
        reference.lower()
    ).ratio()

references = {
    "q1": "Most items can be returned within 30 days of delivery, unused and in their original packaging.",
    "q2": "Power tools such as drills, saws and sanders can be returned within 14 days of delivery, unused and in their original packaging.",
    "q3": "Refunds are issued to the original payment method within 5 to 7 business days after the returned item is received.",
    "q4": "Return shipping is free when an item is faulty or the wrong item was sent.",
    "q5": "Final Sale items cannot be returned.",
}

# Similarity threshold: 50%
SIMILARITY_THRESHOLD = 0.50


@pytest.mark.parametrize(
    "item",
    all_answers(),
    ids=lambda item: item["id"]
)
def test_similarity_against_human_label(item):
    reference = references[item["id"][:2]]

    score = similarity_check(
        item["answer"],
        reference
    )

    result = score >= SIMILARITY_THRESHOLD
    expected = human_labels[item["id"]]
    label = "Good" if expected else "Bad"
    print(
        f"{item['id']}: similarity={score:.2f}, "
        f"human_label={label}"
    )

    assert result == expected, (
        f"{item['id']}: similarity={score:.2f}, "
        f"expected={expected}, got={result}"
    )

def test_question_one_repeated_responses():
    question = next(
        item["question"]
        for item in all_answers()
        if item["id"] == "q1a"
    )

    results = [
        rule_check(question, ask(question))
        for _ in range(10)
    ]

    passed = sum(results)
    print(f"Question 1: {passed}/10 responses passed")

    assert passed >= 8, (
        f"Only {passed}/10 responses passed the rule check"
    )