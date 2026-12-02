
from app.ai.classifier import classify_waste
from app.ai.groq_classifier import classify_waste_with_groq
from app.ai.openrouter_classifier import classify_waste_with_openrouter
from app.ai.verifier import verify_classifications
from app.services.recycling_rules import apply_recycling_rules


PROVIDERS = {
    "Gemini": classify_waste,
    "Groq": classify_waste_with_groq,
    "OpenRouter": classify_waste_with_openrouter,
}


def run_classification_workflow(
    user_input: str,
    usage_collector: dict | None = None,
    selected_provider: str = "all"
) -> dict:
    """Classify waste using one selected provider or all three providers."""

    if not user_input or not user_input.strip():
        raise ValueError("Waste description cannot be empty")

    cleaned_input = user_input.strip()

    if usage_collector is None:
        usage_collector = {}

    selected = selected_provider.strip().lower()

    provider_names = {
        "gemini": "Gemini",
        "groq": "Groq",
        "openrouter": "OpenRouter",
    }

    if selected != "all" and selected not in provider_names:
        raise ValueError(
            "Invalid provider. Select Gemini, Groq, OpenRouter or all."
        )

    selected_names = (
        list(PROVIDERS.keys())
        if selected == "all"
        else [provider_names[selected]]
    )

    results = {
        "Gemini": None,
        "Groq": None,
        "OpenRouter": None,
    }
    errors = {}

    for provider in selected_names:
        try:
            results[provider] = PROVIDERS[provider](
                cleaned_input,
                usage_collector=usage_collector
            )
        except Exception as error:
            errors[provider] = str(error)

    successful_results = [
        result for result in results.values()
        if result is not None
    ]

    if not successful_results:
        raise RuntimeError(
            f"Selected AI provider(s) failed. Errors: {errors}"
        )

    verification_result = verify_classifications(
        gemini_result=results["Gemini"],
        groq_result=results["Groq"],
        openrouter_result=results["OpenRouter"]
    )

    # A single selected provider supplies the classification.
    if len(successful_results) == 1:
        final_classification = successful_results[0]
    elif verification_result["verification_status"] == "verified":
        final_classification = successful_results[0]
    else:
        final_classification = None

    if final_classification is not None:
        final_classification = apply_recycling_rules(
            final_classification
        )

    hazardous_providers = [
        provider
        for provider, result in results.items()
        if result is not None and result.get("hazardous") is True
    ]

    safety_override = None

    if (
        verification_result["verification_status"] == "needs_review"
        and len(hazardous_providers) >= 2
    ):
        hazardous_result = next(
            result
            for result in successful_results
            if result.get("hazardous") is True
        )

        safe_result = apply_recycling_rules(hazardous_result)

        safety_override = {
            "activated": True,
            "reason": (
                "At least two AI providers independently identified "
                "the waste as hazardous. Classification still requires review."
            ),
            "providers_agreeing": hazardous_providers,
            "recommended_action": safe_result["recommended_action"],
            "handling_instructions": safe_result["handling_instructions"],
            "business_rule_warnings": safe_result["business_rule_warnings"]
        }

    return {
        "user_input": cleaned_input,
        "selected_provider": (
            "All Models" if selected == "all"
            else provider_names[selected]
        ),
        "verification": verification_result,
        "final_classification": final_classification,
        "business_rules_applied": final_classification is not None,
        "safety_override": safety_override,
        "safety_rules_applied": safety_override is not None,
        "provider_errors": errors,
        "successful_providers": [
            provider for provider, result in results.items()
            if result is not None
        ],
        "failed_providers": [
            provider for provider in selected_names
            if results[provider] is None
        ],
        "usage_metadata": usage_collector
    }
