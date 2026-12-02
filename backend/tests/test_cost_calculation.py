
import pytest

from app.services.usage_tracker import calculate_estimated_cost


def test_normal_cost_calculation():
    cost = calculate_estimated_cost(
        input_tokens=100_000,
        output_tokens=50_000,
        input_cost_per_million=2.0,
        output_cost_per_million=4.0
    )

    assert cost == pytest.approx(0.40)


def test_zero_token_cost():
    cost = calculate_estimated_cost(
        input_tokens=0,
        output_tokens=0,
        input_cost_per_million=2.0,
        output_cost_per_million=4.0
    )

    assert cost == 0.0


def test_input_tokens_only():
    cost = calculate_estimated_cost(
        input_tokens=100_000,
        output_tokens=0,
        input_cost_per_million=2.0,
        output_cost_per_million=4.0
    )

    assert cost == pytest.approx(0.20)


def test_output_tokens_only():
    cost = calculate_estimated_cost(
        input_tokens=0,
        output_tokens=100_000,
        input_cost_per_million=2.0,
        output_cost_per_million=4.0
    )

    assert cost == pytest.approx(0.40)


def test_negative_input_tokens_rejected():
    with pytest.raises(ValueError):
        calculate_estimated_cost(-100, 50, 2.0, 4.0)


def test_negative_output_tokens_rejected():
    with pytest.raises(ValueError):
        calculate_estimated_cost(100, -50, 2.0, 4.0)


def test_negative_pricing_rejected():
    with pytest.raises(ValueError):
        calculate_estimated_cost(100, 50, -2.0, 4.0)


def test_negative_output_pricing_rejected():
    with pytest.raises(ValueError):
        calculate_estimated_cost(100, 50, 2.0, -4.0)


def test_invalid_pricing_rejected():
    with pytest.raises(ValueError):
        calculate_estimated_cost(100, 50, "invalid", 4.0)


def test_invalid_output_pricing_rejected():
    with pytest.raises(ValueError):
        calculate_estimated_cost(100, 50, 2.0, "invalid")


def test_fractional_token_count_rejected():
    with pytest.raises(ValueError):
        calculate_estimated_cost(100.5, 50, 2.0, 4.0)


@pytest.mark.parametrize("token_value", [True, False])
def test_boolean_input_tokens_rejected(token_value):
    with pytest.raises(ValueError):
        calculate_estimated_cost(
            token_value, 50, 2.0, 4.0
        )


@pytest.mark.parametrize("token_value", [True, False])
def test_boolean_output_tokens_rejected(token_value):
    with pytest.raises(ValueError):
        calculate_estimated_cost(
            100, token_value, 2.0, 4.0
        )


@pytest.mark.parametrize(
    "invalid_rate",
    ["NaN", "Infinity", "-Infinity"]
)
def test_non_finite_input_pricing_rejected(invalid_rate):
    with pytest.raises(ValueError):
        calculate_estimated_cost(
            100, 50, invalid_rate, 4.0
        )


@pytest.mark.parametrize(
    "invalid_rate",
    ["NaN", "Infinity", "-Infinity"]
)
def test_non_finite_output_pricing_rejected(invalid_rate):
    with pytest.raises(ValueError):
        calculate_estimated_cost(
            100, 50, 2.0, invalid_rate
        )
