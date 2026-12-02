
import json

from pydantic import ValidationError

from app.schemas.ai_classification import AIClassification


def extract_json_object(text: str) -> dict:
    """Extract the first complete JSON object from AI response text."""

    start = text.find("{")

    if start == -1:
        raise ValueError("No JSON object found")

    depth = 0
    in_string = False
    escaped = False

    for index in range(start, len(text)):
        char = text[index]

        if in_string:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
            continue

        if char == '"':
            in_string = True
        elif char == "{":
            depth += 1
        elif char == "}":
            depth -= 1

            if depth == 0:
                return json.loads(text[start:index + 1])

    raise ValueError("Incomplete JSON object")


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

    # Validate Markdown code fences when present.
    if result.startswith("```"):
        lines = result.splitlines()

        if (
            len(lines) < 3
            or not lines[-1].strip() == "```"
        ):
            raise ValueError(
                f"{provider_name} returned improperly formatted code fences"
            )

        result = "\n".join(lines[1:-1]).strip()

    try:
        classification = extract_json_object(result)

    except (json.JSONDecodeError, ValueError) as error:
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
