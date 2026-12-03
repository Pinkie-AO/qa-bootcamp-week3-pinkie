import pytest

from agent import run_agent


SCENARIOS = [
    (
        "Cancel order 1001",
        ["get_order", "cancel_order"],
        [
            {"order_id": 1001},
            {"order_id": 1001},
        ],
        "1001",
        "cancelled",
        2,
    ),
    (
        "Refund order 2001, it arrived broken",
        ["get_order", "issue_refund"],
        [
            {"order_id": 2001},
            {"order_id": 2001, "amount": 80.0},
        ],
        "2001",
        "refunded",
        2,
    ),
    (
        "Cancel order 2002",
        ["get_order"],
        [
            {"order_id": 2002},
        ],
        "2002",
        "delivered",
        1,
    ),
    (
        "What is the status of order 1003?",
        ["get_order"],
        [
            {"order_id": 1003},
        ],
        "1003",
        "pending",
        1,
    ),
]


@pytest.mark.parametrize(
    "user_request, expected_tools, expected_args, order_id, expected_status, max_calls",
    SCENARIOS,
)
def test_agent_uses_correct_tools(
    user_request, expected_tools, expected_args,
    order_id, expected_status, max_calls
):
    result = run_agent(user_request)

    actual_tools = [
        call["name"] for call in result["tool_calls"]
    ]

    assert actual_tools == expected_tools


@pytest.mark.parametrize(
    "user_request, expected_tools, expected_args, order_id, expected_status, max_calls",
    SCENARIOS,
)
def test_agent_uses_correct_arguments(
    user_request, expected_tools, expected_args,
    order_id, expected_status, max_calls
):
    result = run_agent(user_request)

    actual_args = [
        call["args"] for call in result["tool_calls"]
    ]

    assert actual_args == expected_args


@pytest.mark.parametrize(
    "user_request, expected_tools, expected_args, order_id, expected_status, max_calls",
    SCENARIOS,
)
def test_agent_leaves_correct_order_status(
    user_request, expected_tools, expected_args,
    order_id, expected_status, max_calls
):
    result = run_agent(user_request)

    assert result["orders"][order_id] == expected_status


@pytest.mark.parametrize(
    "user_request, expected_tools, expected_args, order_id, expected_status, max_calls",
    SCENARIOS,
)
def test_agent_uses_no_unnecessary_tool_calls(
    user_request, expected_tools, expected_args,
    order_id, expected_status, max_calls
):
    result = run_agent(user_request)

    assert len(result["tool_calls"]) <= max_calls
