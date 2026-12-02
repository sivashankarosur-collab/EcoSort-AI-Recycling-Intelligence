
import pytest

from app.services.usage_tracker import (
    get_provider_cost,
    PROVIDER_PRICING
)


@pytest.mark.parametrize(
    "provider",
    ["Gemini", "Groq", "OpenRouter"]
)
def test_free_tier_provider_cost_is_zero(provider):
    cost = get_provider_cost(
        provider=provider,
        input_tokens=10000,
        output_tokens=5000
    )

    assert cost == 0.0


def test_unknown_provider_pricing_rejected():
    with pytest.raises(ValueError):
        get_provider_cost(
            provider="UnknownProvider",
            input_tokens=100,
            output_tokens=100
        )


def test_all_three_providers_configured():
    assert set(PROVIDER_PRICING.keys()) == {
        "Gemini",
        "Groq",
        "OpenRouter"
    }
