
import pytest

from app.utils.ai_response_parser import parse_ai_response


VALID_CLASSIFICATION = {
    "material_name": "Plastic bottle",
    "category": "Plastic",
    "recyclable": True,
    "hazardous": False,
    "confidence_score": 0.95,
    "recommended_action": "Send it to a suitable plastic recycling facility.",
    "handling_instructions": "Empty and rinse the bottle before recycling.",
    "reason": "The material is identified as recyclable plastic."
}


def test_parse_valid_json():
    result = parse_ai_response(
        __import__("json").dumps(VALID_CLASSIFICATION),
        "TestProvider"
    )

    assert result["category"] == "Plastic"
    assert result["recyclable"] is True


def test_parse_markdown_fenced_json():
    import json

    response = f"```json\n{json.dumps(VALID_CLASSIFICATION)}\n```"

    result = parse_ai_response(response, "TestProvider")

    assert result["category"] == "Plastic"


def test_parse_list_response():
    import json

    response = [
        {"type": "text", "text": json.dumps(VALID_CLASSIFICATION)}
    ]

    result = parse_ai_response(response, "TestProvider")

    assert result["material_name"] == "Plastic bottle"


def test_invalid_json_raises_value_error():
    with pytest.raises(ValueError, match="invalid JSON"):
        parse_ai_response("{invalid json}", "TestProvider")


def test_invalid_schema_raises_value_error():
    with pytest.raises(ValueError, match="invalid classification data"):
        parse_ai_response(
            '{"material_name": "Plastic bottle"}',
            "TestProvider"
        )


def test_empty_response_raises_value_error():
    with pytest.raises(ValueError, match="empty response"):
        parse_ai_response("", "TestProvider")


def test_unsupported_response_format():
    with pytest.raises(ValueError, match="unsupported response format"):
        parse_ai_response(12345, "TestProvider")


def test_malformed_code_fence_raises_value_error():
    with pytest.raises(ValueError, match="improperly formatted code fences"):
        parse_ai_response(
            '```json\n{"category": "Plastic"}',
            "TestProvider"
        )


def test_extra_fields_are_rejected():
    import json

    invalid_data = {
        **VALID_CLASSIFICATION,
        "unexpected_field": "not allowed"
    }

    with pytest.raises(ValueError, match="invalid classification data"):
        parse_ai_response(json.dumps(invalid_data), "TestProvider")
