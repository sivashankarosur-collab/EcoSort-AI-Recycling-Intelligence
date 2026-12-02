
from app.ai.config import get_openrouter_model
from app.ai.prompts import WASTE_CLASSIFICATION_PROMPT
from app.utils.ai_response_parser import parse_ai_response


def classify_waste_with_openrouter(
    user_input: str,
    usage_collector: dict | None = None
) -> dict:

    if not user_input or not user_input.strip():
        raise ValueError("Waste description cannot be empty")

    # Initialize OpenRouter
    model = get_openrouter_model()

    # Prepare prompt
    prompt = WASTE_CLASSIFICATION_PROMPT.replace(
        "{user_input}",
        user_input.strip()
    )

    # Invoke OpenRouter
    response = model.invoke(prompt)

    # Capture token usage
    if usage_collector is not None:
        usage = getattr(response, "usage_metadata", None) or {}

        # OpenRouter may provide usage in response_metadata
        if not usage:
            metadata = getattr(response, "response_metadata", {}) or {}
            usage = metadata.get("token_usage", {}) or {}

        input_tokens = usage.get(
            "input_tokens",
            usage.get("prompt_tokens", 0)
        )
        output_tokens = usage.get(
            "output_tokens",
            usage.get("completion_tokens", 0)
        )

        usage_collector["OpenRouter"] = {
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": usage.get(
                "total_tokens",
                input_tokens + output_tokens
            ),
            "model_name": getattr(model, "model_name", "openrouter/free")
        }

    # Parse and validate AI response
    return parse_ai_response(
        response.content,
        provider_name="OpenRouter"
    )
