
import json

from pydantic import ValidationError

from app.schemas.ai_classification import AIClassification


def parse_ai_response(response_content, provider_name: str) -> dict:
    """Parse and validate structured JSON from an AI provider."""

    if not provider_name or not provider_name.strip():
        raise ValueError("Provider name cannot be empty")

    if isinstance(response_content, list):
        text_parts = []

        for block in response_content:
            if isinstance(block, str):
                text_parts.append(block)
            elif isinstance(block, dict) and block.get("type") == "text":
                text_parts.append(block.get("text", ""))

        result = "\n".join(text_parts)

    elif isinstance(response_content, str):
        result = response_content

    else:
        raise ValueError(
            f"{provider_name} returned an unsupported response format"
        )

    result = result.strip()

    if not result:
        raise ValueError(f"{provider_name} returned an empty response")

    # Remove Markdown code fences.
    if result.startswith("```"):
        lines = result.splitlines()
        if len(lines) >= 3 and lines[-1].strip().startswith("```"):
            result = "\n".join(lines[1:-1]).strip()

    # Extract JSON if the model adds text around it.
    if not result.startswith("{"):
        start = result.find("{")
        end = result.rfind("}")
        if start != -1 and end > start:
            result = result[start:end + 1]

    try:
        classification = json.loads(result)
    except json.JSONDecodeError as error:
        raise ValueError(
            f"{provider_name} returned invalid JSON: {error}"
        ) from error

    try:
        validated_result = AIClassification.model_validate(classification)

    except ValidationError as error:
        details = "; ".join(
            f"{'.'.join(str(part) for part in item['loc'])}: {item['msg']}"
            for item in error.errors()
        )

        raise ValueError(
            f"{provider_name} returned invalid classification data: {details}"
        ) from error

    return validated_result.model_dump()
