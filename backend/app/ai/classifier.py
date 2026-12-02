
import time

from app.ai.config import get_gemini_model
from app.ai.prompts import WASTE_CLASSIFICATION_PROMPT
from app.utils.ai_response_parser import parse_ai_response


def classify_waste(
    user_input: str,
    usage_collector: dict | None = None
) -> dict:

    if not user_input or not user_input.strip():
        raise ValueError("Waste description cannot be empty")

    model = get_gemini_model()

    prompt = WASTE_CLASSIFICATION_PROMPT.replace(
        "{user_input}",
        user_input.strip()
    )

    # Retry temporary Gemini availability failures.
    response = None

    for attempt in range(3):
        try:
            response = model.invoke(prompt)
            break

        except Exception as error:
            error_message = str(error)
            is_temporary = (
                "503" in error_message
                or "UNAVAILABLE" in error_message.upper()
                or "429" in error_message
                or "RESOURCE_EXHAUSTED" in error_message.upper()
            )

            if not is_temporary or attempt == 2:
                raise

            time.sleep(2 ** attempt)

    if response is None:
        raise RuntimeError("Gemini did not return a response.")

    if usage_collector is not None:
        usage = getattr(response, "usage_metadata", None) or {}

        usage_collector["Gemini"] = {
            "input_tokens": usage.get("input_tokens", 0),
            "output_tokens": usage.get("output_tokens", 0),
            "total_tokens": usage.get("total_tokens", 0),
            "model_name": getattr(model, "model", "gemini")
        }

    return parse_ai_response(
        response.content,
        provider_name="Gemini"
    )
