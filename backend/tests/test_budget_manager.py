
from decimal import Decimal
from unittest.mock import patch

import pytest

from app.services.budget_manager import (
    check_monthly_budget,
    MONTHLY_AI_BUDGET
)


def test_request_allowed_within_budget():
    with patch(
        "app.services.budget_manager.get_current_month_spending",
        return_value=Decimal("20.00")
    ):
        result = check_monthly_budget(
            db=None,
            estimated_request_cost=10.00
        )

    assert result["allowed"] is True
    assert result["spent"] == 20.0
    assert result["remaining"] == 80.0


def test_request_rejected_when_budget_exceeded():
    with patch(
        "app.services.budget_manager.get_current_month_spending",
        return_value=Decimal("95.00")
    ):
        result = check_monthly_budget(
            db=None,
            estimated_request_cost=10.00
        )

    assert result["allowed"] is False
    assert result["remaining"] == 5.0


def test_request_allowed_at_exact_budget_boundary():
    with patch(
        "app.services.budget_manager.get_current_month_spending",
        return_value=Decimal("90.00")
    ):
        result = check_monthly_budget(
            db=None,
            estimated_request_cost=10.00
        )

    assert result["allowed"] is True
    assert result["remaining"] == 10.0


def test_request_rejected_when_budget_already_exhausted():
    with patch(
        "app.services.budget_manager.get_current_month_spending",
        return_value=MONTHLY_AI_BUDGET
    ):
        result = check_monthly_budget(
            db=None,
            estimated_request_cost=0.0
        )

    assert result["allowed"] is False
    assert result["remaining"] == 0.0


def test_zero_cost_request_allowed_within_budget():
    with patch(
        "app.services.budget_manager.get_current_month_spending",
        return_value=Decimal("0.00")
    ):
        result = check_monthly_budget(
            db=None,
            estimated_request_cost=0.0
        )

    assert result["allowed"] is True


def test_negative_request_cost_rejected():
    with pytest.raises(ValueError):
        check_monthly_budget(
            db=None,
            estimated_request_cost=-1.0
        )


def test_invalid_request_cost_rejected():
    with pytest.raises(ValueError):
        check_monthly_budget(
            db=None,
            estimated_request_cost="invalid"
        )
