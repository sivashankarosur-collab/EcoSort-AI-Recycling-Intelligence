
import pytest
from unittest.mock import patch

from app.workflows.classification_workflow import (
    run_classification_workflow
)


def create_classification(
    category="Plastic",
    recyclable=True,
    hazardous=False
):
    return {
        "material_name": "Plastic water bottle",
        "category": category,
        "recyclable": recyclable,
        "hazardous": hazardous,
        "confidence_score": 0.95,
        "recommended_action": "Recycle the clean plastic bottle.",
        "handling_instructions": "Rinse the bottle before recycling.",
        "reason": "Classification based on the supplied material description."
    }


def test_gemini_failure_with_groq_and_openrouter_success():
    with patch(
        "app.workflows.classification_workflow.classify_waste",
        side_effect=Exception("Gemini unavailable")
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_groq",
        return_value=create_classification()
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_openrouter",
        return_value=create_classification()
    ):
        result = run_classification_workflow("Used plastic water bottles")

    assert result["verification"]["verification_status"] == "verified"
    assert result["successful_providers"] == ["Groq", "OpenRouter"]
    assert result["failed_providers"] == ["Gemini"]
    assert result["final_classification"] is not None


def test_groq_failure_with_other_providers_success():
    with patch(
        "app.workflows.classification_workflow.classify_waste",
        return_value=create_classification()
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_groq",
        side_effect=Exception("Groq unavailable")
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_openrouter",
        return_value=create_classification()
    ):
        result = run_classification_workflow("Used plastic water bottles")

    assert result["verification"]["verification_status"] == "verified"
    assert result["successful_providers"] == ["Gemini", "OpenRouter"]
    assert result["failed_providers"] == ["Groq"]


def test_openrouter_failure_with_other_providers_success():
    with patch(
        "app.workflows.classification_workflow.classify_waste",
        return_value=create_classification()
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_groq",
        return_value=create_classification()
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_openrouter",
        side_effect=Exception("OpenRouter unavailable")
    ):
        result = run_classification_workflow("Used plastic water bottles")

    assert result["verification"]["verification_status"] == "verified"
    assert result["successful_providers"] == ["Gemini", "Groq"]
    assert result["failed_providers"] == ["OpenRouter"]


def test_single_provider_fallback():
    with patch(
        "app.workflows.classification_workflow.classify_waste",
        side_effect=Exception("Gemini unavailable")
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_groq",
        return_value=create_classification()
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_openrouter",
        side_effect=Exception("OpenRouter unavailable")
    ):
        result = run_classification_workflow("Used plastic water bottles")

    assert result["successful_providers"] == ["Groq"]
    assert result["verification"]["verification_status"] == "needs_review"
    assert result["final_classification"] is not None


def test_all_providers_failure():
    with patch(
        "app.workflows.classification_workflow.classify_waste",
        side_effect=Exception("Gemini unavailable")
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_groq",
        side_effect=Exception("Groq unavailable")
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_openrouter",
        side_effect=Exception("OpenRouter unavailable")
    ):
        with pytest.raises(RuntimeError, match="All AI providers failed"):
            run_classification_workflow("Used plastic water bottles")


def test_empty_input_rejected():
    with pytest.raises(
        ValueError,
        match="Waste description cannot be empty"
    ):
        run_classification_workflow("   ")


def test_model_disagreement_does_not_select_final_classification():
    with patch(
        "app.workflows.classification_workflow.classify_waste",
        return_value=create_classification(category="Plastic")
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_groq",
        return_value=create_classification(
            category="Paper",
            recyclable=True
        )
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_openrouter",
        return_value=create_classification(category="Glass")
    ):
        result = run_classification_workflow("Unknown waste material")

    assert result["verification"]["verification_status"] == "needs_review"
    assert result["final_classification"] is None
    assert result["business_rules_applied"] is False
    assert result["safety_rules_applied"] is False


def test_hazardous_safety_override_when_two_providers_agree():
    with patch(
        "app.workflows.classification_workflow.classify_waste",
        return_value=create_classification(
            category="Hazardous",
            recyclable=False,
            hazardous=True
        )
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_groq",
        return_value=create_classification(
            category="Hazardous",
            recyclable=False,
            hazardous=True
        )
    ), patch(
        "app.workflows.classification_workflow.classify_waste_with_openrouter",
        return_value=create_classification(
            category="Plastic",
            recyclable=True,
            hazardous=False
        )
    ):
        result = run_classification_workflow("Unknown potentially hazardous waste")

    assert result["verification"]["verification_status"] == "needs_review"
    assert result["final_classification"] is None
    assert result["safety_rules_applied"] is True
    assert result["safety_override"]["activated"] is True
    assert len(result["safety_override"]["providers_agreeing"]) == 2
    assert result["safety_override"]["recommended_action"]
    assert result["safety_override"]["handling_instructions"]
