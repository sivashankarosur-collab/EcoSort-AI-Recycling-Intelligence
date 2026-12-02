
import pytest
from unittest.mock import patch

from app.workflows.classification_workflow import (
    run_classification_workflow
)


def create_classification():
    return {
        "material_name": "Plastic bottle",
        "category": "Plastic",
        "recyclable": True,
        "hazardous": False,
        "confidence_score": 0.95,
        "recommended_action": "Recycle the clean plastic bottle.",
        "handling_instructions": "Rinse before recycling.",
        "reason": "Plastic bottles are commonly recyclable."
    }


def create_usage(input_tokens=100, output_tokens=50, model_name="test-model"):
    return {
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": input_tokens + output_tokens,
        "model_name": model_name
    }


def test_token_usage_collection():

    usage_data = {
        "Gemini": create_usage(100, 50, "test-gemini"),
        "Groq": create_usage(200, 100, "test-groq"),
        "OpenRouter": create_usage(150, 75, "test-openrouter")
    }

    def mock_provider(provider):
        def classify(text, usage_collector):
            usage_collector.update({
                provider: usage_data[provider]
            })
            return create_classification()
        return classify

    with patch(
        "app.workflows.classification_workflow.classify_waste",
        side_effect=mock_provider("Gemini")
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_groq",
        side_effect=mock_provider("Groq")
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_openrouter",
        side_effect=mock_provider("OpenRouter")
    ):

        collected_usage = {}

        result = run_classification_workflow(
            "Used plastic water bottles",
            usage_collector=collected_usage
        )

    assert result["verification"]["verification_status"] == "verified"

    assert collected_usage["Gemini"]["total_tokens"] == 150
    assert collected_usage["Groq"]["total_tokens"] == 300
    assert collected_usage["OpenRouter"]["total_tokens"] == 225

    total_tokens = sum(
        usage["total_tokens"]
        for usage in collected_usage.values()
    )

    assert total_tokens == 675


def test_token_usage_collector_defaults_to_empty():

    with patch(
        "app.workflows.classification_workflow.classify_waste",
        return_value=create_classification()
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_groq",
        return_value=create_classification()
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_openrouter",
        return_value=create_classification()
    ):

        result = run_classification_workflow(
            "Used plastic water bottles"
        )

    assert result["usage_metadata"] == {}


def test_token_usage_is_collected_when_one_provider_fails():

    collected_usage = {}

    def successful_provider(text, usage_collector):
        usage_collector["Groq"] = create_usage(200, 100)
        return create_classification()

    with patch(
        "app.workflows.classification_workflow.classify_waste",
        side_effect=Exception("Gemini unavailable")
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_groq",
        side_effect=successful_provider
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_openrouter",
        side_effect=Exception("OpenRouter unavailable")
    ):

        result = run_classification_workflow(
            "Used plastic water bottles",
            usage_collector=collected_usage
        )

    assert result["successful_providers"] == ["Groq"]
    assert collected_usage["Groq"]["total_tokens"] == 300


def test_usage_collector_preserves_provider_metadata():

    collected_usage = {
        "ExistingProvider": {
            "input_tokens": 10,
            "output_tokens": 5,
            "total_tokens": 15,
            "model_name": "existing-model"
        }
    }

    with patch(
        "app.workflows.classification_workflow.classify_waste",
        return_value=create_classification()
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_groq",
        return_value=create_classification()
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_openrouter",
        return_value=create_classification()
    ):

        run_classification_workflow(
            "Used plastic water bottles",
            usage_collector=collected_usage
        )

    assert "ExistingProvider" in collected_usage
