
from app.ai.verifier import verify_classifications


def make_classification(
    category="Plastic",
    recyclable=True,
    hazardous=False
):
    return {
        "material_name": "Plastic bottle",
        "category": category,
        "recyclable": recyclable,
        "hazardous": hazardous,
        "confidence_score": 0.95,
        "recommended_action": "Send to an appropriate recycling facility.",
        "handling_instructions": "Keep the material clean and dry.",
        "reason": "The material properties match the selected category."
    }


def test_verifier_detects_recyclability_disagreement():
    gemini_result = make_classification(
        recyclable=True
    )

    groq_result = make_classification(
        recyclable=False
    )

    verification = verify_classifications(
        gemini_result,
        groq_result
    )

    assert verification["verification_status"] == "needs_review"
    assert verification["providers_count"] == 2

    disagreement_fields = [
        item["field"]
        for item in verification["disagreements"]
    ]

    assert "recyclable" in disagreement_fields


def test_verifier_detects_category_disagreement():
    gemini_result = make_classification(
        category="Plastic"
    )

    groq_result = make_classification(
        category="Metal"
    )

    verification = verify_classifications(
        gemini_result,
        groq_result
    )

    assert verification["verification_status"] == "needs_review"

    disagreement_fields = [
        item["field"]
        for item in verification["disagreements"]
    ]

    assert "category" in disagreement_fields


def test_verifier_accepts_matching_classifications():
    gemini_result = make_classification()
    groq_result = make_classification()

    verification = verify_classifications(
        gemini_result,
        groq_result
    )

    assert verification["verification_status"] == "verified"
    assert verification["agreement_percentage"] == 100.0
    assert verification["disagreements"] == []
