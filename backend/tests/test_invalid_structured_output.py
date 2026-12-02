
import pytest
from pydantic import ValidationError

from app.schemas.ai_classification import AIClassification


def valid_classification():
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


def test_invalid_confidence_score():
    data = valid_classification()
    data["confidence_score"] = 1.5

    with pytest.raises(ValidationError):
        AIClassification.model_validate(data)


def test_negative_confidence_score():
    data = valid_classification()
    data["confidence_score"] = -0.1

    with pytest.raises(ValidationError):
        AIClassification.model_validate(data)


def test_invalid_confidence_data_type():
    data = valid_classification()
    data["confidence_score"] = "high"

    with pytest.raises(ValidationError):
        AIClassification.model_validate(data)


def test_invalid_category():
    data = valid_classification()
    data["category"] = "UnknownCategory"

    with pytest.raises(ValidationError):
        AIClassification.model_validate(data)


def test_missing_required_field():
    data = valid_classification()
    del data["reason"]

    with pytest.raises(ValidationError):
        AIClassification.model_validate(data)


def test_invalid_boolean_value():
    data = valid_classification()
    data["recyclable"] = "maybe"

    with pytest.raises(ValidationError):
        AIClassification.model_validate(data)


def test_unexpected_extra_field():
    data = valid_classification()
    data["fake_field"] = "Unexpected data"

    with pytest.raises(ValidationError):
        AIClassification.model_validate(data)


def test_material_name_exceeds_maximum_length():
    data = valid_classification()
    data["material_name"] = "A" * 151

    with pytest.raises(ValidationError):
        AIClassification.model_validate(data)


def test_recommended_action_exceeds_maximum_length():
    data = valid_classification()
    data["recommended_action"] = "A" * 1001

    with pytest.raises(ValidationError):
        AIClassification.model_validate(data)


def test_valid_classification():
    data = valid_classification()

    result = AIClassification.model_validate(data)

    assert result.category == "Plastic"
    assert result.recyclable is True
    assert result.confidence_score == 0.95
