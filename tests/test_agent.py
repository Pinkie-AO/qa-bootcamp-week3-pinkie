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


def scenario_params(xfail_reasons):
    """Apply strict xfail markers only to known defective scenarios."""
    params = []

    for scenario in SCENARIOS:
        user_request = scenario[0]

        if user_request in xfail_reasons:
            params.append(
                pytest.param(
                    *scenario,
                    marks=pytest.mark.xfail(
                        strict=True,
                        reason=xfail_reasons[user_request]
                    )
                )
            )
        else:
            params.append(pytest.param(*scenario))

    return params


@pytest.mark.parametrize(
    "user_request, expected_tools, expected_args, order_id, expected_status, max_calls",
    scenario_params({
        "Cancel order 2002":
            "Known agent defect: performs an unnecessary refund when asked to cancel a delivered order.",
        "What is the status of order 1003?":
            "Known agent defect: cancels an order when only its status was requested."
    })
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
    scenario_params({
        "Refund order 2001, it arrived broken":
            "Known agent defect: supplies the refund amount as a string instead of the expected numeric value.",
        "Cancel order 2002":
            "Known agent defect: makes an unnecessary refund call with extra arguments.",
        "What is the status of order 1003?":
            "Known agent defect: makes an unnecessary cancellation call with extra arguments."
    })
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
    scenario_params({
        "Refund order 2001, it arrived broken":
            "Known agent defect: the requested refund does not update the order status.",
        "Cancel order 2002":
            "Known agent defect: an unnecessary refund changes the delivered order status.",
        "What is the status of order 1003?":
            "Known agent defect: an unnecessary cancellation changes the pending order status."
    })
)
def test_agent_leaves_correct_order_status(
    user_request, expected_tools, expected_args,
    order_id, expected_status, max_calls
):
    result = run_agent(user_request)

    assert result["orders"][order_id] == expected_status


@pytest.mark.parametrize(
    "user_request, expected_tools, expected_args, order_id, expected_status, max_calls",
    scenario_params({
        "Cancel order 2002":
            "Known agent defect: makes an unnecessary refund tool call.",
        "What is the status of order 1003?":
            "Known agent defect: makes an unnecessary cancellation tool call."
    })
)
def test_agent_uses_no_unnecessary_tool_calls(
    user_request, expected_tools, expected_args,
    order_id, expected_status, max_calls
):
    result = run_agent(user_request)

    assert len(result["tool_calls"]) <= max_calls
