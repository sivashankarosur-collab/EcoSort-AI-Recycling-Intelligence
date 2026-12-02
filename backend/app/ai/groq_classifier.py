
from app.ai.config import get_groq_model
from app.ai.prompts import WASTE_CLASSIFICATION_PROMPT
from app.utils.ai_response_parser import parse_ai_response


def classify_waste_with_groq(
    user_input: str,
    usage_collector: dict | None = None
) -> dict:

    if not user_input or not user_input.strip():
        raise ValueError("Waste description cannot be empty")

    model = get_groq_model()

    prompt = WASTE_CLASSIFICATION_PROMPT.replace(
        "{user_input}",
        user_input.strip()
    )

    # Force JSON output from Groq.
    response = model.invoke(
        prompt,
        response_format={"type": "json_object"}
    )

    if usage_collector is not None:
        usage = getattr(response, "usage_metadata", None) or {}

        usage_collector["Groq"] = {
            "input_tokens": usage.get("input_tokens", 0),
            "output_tokens": usage.get("output_tokens", 0),
            "total_tokens": usage.get("total_tokens", 0),
            "model_name": getattr(model, "model_name", "groq")
        }

    return parse_ai_response(
        response.content,
        provider_name="Groq"
    )
