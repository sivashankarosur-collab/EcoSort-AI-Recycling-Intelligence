
from datetime import datetime, timezone
from decimal import Decimal

from sqlalchemy import func

from app.models.entities import AIUsage


# Monthly AI budget.
# Keep this in the same currency as the configured provider prices.
MONTHLY_AI_BUDGET = Decimal("100.00")


def get_current_month_spending(db) -> Decimal:
    """Calculate total AI spending in the current UTC month."""

    now = datetime.now(timezone.utc)

    month_start = datetime(
        now.year,
        now.month,
        1,
        tzinfo=timezone.utc
    )

    total_spending = (
        db.query(func.sum(AIUsage.estimated_cost))
        .filter(AIUsage.created_at >= month_start)
        .scalar()
    )

    return Decimal(str(total_spending or 0))


def check_monthly_budget(
    db,
    estimated_request_cost: float = 0.0
) -> dict:
    """Check whether the estimated request fits within the monthly budget."""

    try:
        request_cost = Decimal(str(estimated_request_cost))
    except Exception:
        raise ValueError("Invalid estimated request cost.")

    if not request_cost.is_finite() or request_cost < 0:
        raise ValueError(
            "Estimated request cost cannot be negative or invalid."
        )

    spent = get_current_month_spending(db)
    remaining = MONTHLY_AI_BUDGET - spent

    allowed = (
        spent < MONTHLY_AI_BUDGET
        and request_cost <= remaining
    )

    return {
        "allowed": allowed,
        "monthly_budget": float(MONTHLY_AI_BUDGET),
        "spent": float(spent),
        "remaining": float(max(remaining, Decimal("0"))),
        "estimated_request_cost": float(request_cost)
    }
