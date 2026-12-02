
import pytest

from app.ai.verifier import verify_classifications


def create_classification(
    category="Plastic",
    recyclable=True,
    hazardous=False
):
    return {
        "material_name": "Waste material",
        "category": category,
        "recyclable": recyclable,
        "hazardous": hazardous,
        "confidence_score": 0.95,
        "recommended_action": "Send the material to an appropriate recycling facility.",
        "handling_instructions": "Handle carefully and follow local waste guidelines.",
        "reason": "Classification based on the supplied material description."
    }


def test_unanimous_model_agreement():
    result = verify_classifications(
        gemini_result=create_classification(),
        groq_result=create_classification(),
        openrouter_result=create_classification()
    )

    assert result["verification_status"] == "verified"
    assert result["agreement_percentage"] == 100.0
    assert result["disagreements"] == []


def test_model_category_disagreement():
    result = verify_classifications(
        gemini_result=create_classification(category="Plastic"),
        groq_result=create_classification(category="Hazardous"),
        openrouter_result=create_classification(category="Plastic")
    )

    assert result["verification_status"] == "needs_review"
    assert result["agreement_percentage"] < 100

    disagreement_fields = [
        item["field"] for item in result["disagreements"]
    ]

    assert "category" in disagreement_fields


def test_hazardous_status_disagreement():
    result = verify_classifications(
        gemini_result=create_classification(hazardous=False),
        groq_result=create_classification(hazardous=True),
        openrouter_result=create_classification(hazardous=False)
    )

    assert result["verification_status"] == "needs_review"

    disagreement_fields = [
        item["field"] for item in result["disagreements"]
    ]

    assert "hazardous" in disagreement_fields


def test_only_one_provider_available():
    result = verify_classifications(
        groq_result=create_classification()
    )

    assert result["verification_status"] == "needs_review"
    assert result["providers_count"] == 1


def test_no_provider_results():
    with pytest.raises(ValueError):
        verify_classifications()


def test_two_providers_disagree():
    result = verify_classifications(
        gemini_result=create_classification(category="Plastic"),
        groq_result=create_classification(category="Hazardous")
    )

    assert result["verification_status"] == "needs_review"
    assert result["agreement_percentage"] < 100


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
