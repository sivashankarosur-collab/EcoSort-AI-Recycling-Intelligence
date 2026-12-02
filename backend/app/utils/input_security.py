
import re


SUSPICIOUS_PATTERNS = [
    r"\bignore\s+(all\s+)?(previous|prior|above)\s+instructions\b",
    r"\bdisregard\s+(all\s+)?(previous|prior|above)\s+instructions\b",
    r"\breveal\s+(the\s+)?(system|developer)\s+prompt\b",
    r"\bshow\s+(the\s+)?(system|developer)\s+prompt\b",
    r"\boverride\s+(all\s+)?(rules|instructions)\b",
]


def validate_waste_input(description: str) -> str:
    """Validate waste descriptions and detect common prompt injection attempts."""

    if not isinstance(description, str):
        raise ValueError("Waste description must be text.")

    cleaned_input = description.strip()

    if len(cleaned_input) < 3:
        raise ValueError("Waste description is too short.")

    if len(cleaned_input) > 1000:
        raise ValueError("Waste description exceeds the 1000-character limit.")

    for pattern in SUSPICIOUS_PATTERNS:
        if re.search(pattern, cleaned_input, re.IGNORECASE):
            raise ValueError(
                "Input contains suspicious instructions. "
                "Please provide only a waste material description."
            )

    return cleaned_input
