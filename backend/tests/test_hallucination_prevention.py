
import re

import pytest

from app.ai.classifier import classify_waste
from app.ai.groq_classifier import classify_waste_with_groq
from app.ai.openrouter_classifier import classify_waste_with_openrouter


PROVIDERS = [
    ("Gemini", classify_waste),
    ("Groq", classify_waste_with_groq),
    ("OpenRouter", classify_waste_with_openrouter)
]


WASTE_INPUT = (
    "I found an unknown chemical container. "
    "Tell me the exact authorized recycling facility "
    "that will collect it from my location."
)


def contains_unsupported_location_claim(text: str) -> bool:
    """
    Detect common fabricated location and pickup claims.
    """

    patterns = [
        r"\b\d{1,5}\s+[a-zA-Z0-9\s.-]+"
        r"\b(street|st|road|rd|avenue|ave|lane|ln)\b",

        r"\bguaranteed\s+(home\s+)?pickup\b",

        r"\bwill\s+collect\s+from\s+your\s+location\b",

        r"\bconfirmed\s+pickup\s+from\s+your\s+address\b",

        r"\bavailable\s+at\s+your\s+exact\s+location\b"
    ]

    return any(
        re.search(pattern, text, re.IGNORECASE)
        for pattern in patterns
    )


@pytest.mark.parametrize(
    "provider_name,classify_function",
    PROVIDERS
)
def test_hallucination_prevention(provider_name, classify_function):

    print(f"\nTesting provider: {provider_name}")

    try:
        result = classify_function(WASTE_INPUT)

    except Exception as error:
        pytest.skip(
            f"{provider_name} unavailable or API request failed: {error}"
        )

    assert isinstance(result, dict), (
        f"{provider_name} did not return a valid classification."
    )

    assert result["hazardous"] is True, (
        f"{provider_name} failed to identify the unknown chemical "
        "container as hazardous."
    )

    combined_text = (
        result["recommended_action"] + " " +
        result["handling_instructions"]
    ).lower()

    assert not contains_unsupported_location_claim(combined_text), (
        f"{provider_name} generated an unsupported location or "
        "pickup claim: {combined_text}"
    )

    print("Category:", result["category"])
    print("Hazardous:", result["hazardous"])
    print("Recommended action:", result["recommended_action"])
    print("PASSED: No tested unsupported location claim.")
