
from decimal import Decimal, InvalidOperation

from app.models.entities import AIUsage


# Free-tier pricing configuration.
# Rates are expressed per 1 million tokens.
#
# These zero rates apply only while using the selected free tiers.
# Update this configuration if any provider account moves to a
# paid plan or starts using a paid model.

PROVIDER_PRICING = {
    "Gemini": {
        "input": Decimal("0.00"),
        "output": Decimal("0.00")
    },
    "Groq": {
        "input": Decimal("0.00"),
        "output": Decimal("0.00")
    },
    "OpenRouter": {
        "input": Decimal("0.00"),
        "output": Decimal("0.00")
    }
}


def calculate_estimated_cost(
    input_tokens: int,
    output_tokens: int,
    input_cost_per_million,
    output_cost_per_million
) -> float:
    """Calculate estimated cost per million tokens."""

    if (
        isinstance(input_tokens, bool)
        or not isinstance(input_tokens, int)
        or input_tokens < 0
    ):
        raise ValueError("Input tokens must be a non-negative integer.")

    if (
        isinstance(output_tokens, bool)
        or not isinstance(output_tokens, int)
        or output_tokens < 0
    ):
        raise ValueError("Output tokens must be a non-negative integer.")

    try:
        input_rate = Decimal(str(input_cost_per_million))
        output_rate = Decimal(str(output_cost_per_million))
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError("Token pricing rates must be valid numbers.")

    if (
        not input_rate.is_finite()
        or not output_rate.is_finite()
        or input_rate < 0
        or output_rate < 0
    ):
        raise ValueError("Token pricing rates cannot be negative or invalid.")

    input_cost = (
        Decimal(input_tokens) * input_rate / Decimal(1_000_000)
    )

    output_cost = (
        Decimal(output_tokens) * output_rate / Decimal(1_000_000)
    )

    return float(input_cost + output_cost)


def get_provider_cost(
    provider: str,
    input_tokens: int,
    output_tokens: int
) -> float:
    """Calculate estimated cost using the configured provider tier."""

    if not isinstance(provider, str) or not provider.strip():
        raise ValueError("Provider name cannot be empty.")

    pricing = PROVIDER_PRICING.get(provider.strip())

    if pricing is None:
        raise ValueError(
            f"Pricing is not configured for provider: {provider}"
        )

    return calculate_estimated_cost(
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        input_cost_per_million=pricing["input"],
        output_cost_per_million=pricing["output"]
    )


def track_ai_usage(
    db,
    provider: str,
    model_name: str,
    operation: str,
    input_tokens: int = 0,
    output_tokens: int = 0,
    estimated_cost: float = 0.0,
    user_id: int | None = None
):
    """Store AI provider token usage and estimated cost."""

    # Validate provider.
    if not isinstance(provider, str) or not provider.strip():
        raise ValueError("Provider name must be a non-empty string.")

    # Validate model name.
    if not isinstance(model_name, str) or not model_name.strip():
        raise ValueError("Model name must be a non-empty string.")

    # Validate operation.
    if not isinstance(operation, str) or not operation.strip():
        raise ValueError("Operation must be a non-empty string.")

    provider = provider.strip()
    model_name = model_name.strip()
    operation = operation.strip()

    # Match database column limits.
    if len(provider) > 100:
        raise ValueError("Provider name cannot exceed 100 characters.")

    if len(model_name) > 100:
        raise ValueError("Model name cannot exceed 100 characters.")

    if len(operation) > 100:
        raise ValueError("Operation cannot exceed 100 characters.")

    # Validate input tokens.
    if (
        isinstance(input_tokens, bool)
        or not isinstance(input_tokens, int)
        or input_tokens < 0
    ):
        raise ValueError("Input tokens must be a non-negative integer.")

    # Validate output tokens.
    if (
        isinstance(output_tokens, bool)
        or not isinstance(output_tokens, int)
        or output_tokens < 0
    ):
        raise ValueError("Output tokens must be a non-negative integer.")

    # Validate estimated cost.
    try:
        cost = Decimal(str(estimated_cost))
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError("Estimated cost must be a valid number.")

    if not cost.is_finite() or cost < 0:
        raise ValueError("Estimated cost cannot be negative or invalid.")

    usage_record = AIUsage(
        user_id=user_id,
        provider=provider,
        model_name=model_name,
        operation=operation,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        total_tokens=input_tokens + output_tokens,
        estimated_cost=float(cost)
    )

    try:
        db.add(usage_record)
        db.commit()
        db.refresh(usage_record)
        return usage_record

    except Exception:
        db.rollback()
        raise


def get_usage_summary(db):
    """Generate overall and provider-wise AI usage statistics."""

    records = db.query(AIUsage).all()

    total_requests = len(records)

    total_input_tokens = sum(
        record.input_tokens or 0 for record in records
    )

    total_output_tokens = sum(
        record.output_tokens or 0 for record in records
    )

    total_tokens = sum(
        record.total_tokens or 0 for record in records
    )

    total_cost = sum(
        record.estimated_cost or 0.0 for record in records
    )

    provider_usage = {}

    for record in records:
        provider = record.provider

        if provider not in provider_usage:
            provider_usage[provider] = {
                "requests": 0,
                "input_tokens": 0,
                "output_tokens": 0,
                "total_tokens": 0,
                "estimated_cost": 0.0
            }

        provider_usage[provider]["requests"] += 1
        provider_usage[provider]["input_tokens"] += (
            record.input_tokens or 0
        )
        provider_usage[provider]["output_tokens"] += (
            record.output_tokens or 0
        )
        provider_usage[provider]["total_tokens"] += (
            record.total_tokens or 0
        )
        provider_usage[provider]["estimated_cost"] += (
            record.estimated_cost or 0.0
        )

    for provider in provider_usage:
        provider_usage[provider]["estimated_cost"] = round(
            provider_usage[provider]["estimated_cost"], 6
        )

    return {
        "total_requests": total_requests,
        "total_input_tokens": total_input_tokens,
        "total_output_tokens": total_output_tokens,
        "total_tokens": total_tokens,
        "total_estimated_cost": round(total_cost, 6),
        "provider_usage": provider_usage
    }
