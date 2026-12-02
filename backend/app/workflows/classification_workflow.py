
from app.ai.classifier import classify_waste
from app.ai.groq_classifier import classify_waste_with_groq
from app.ai.openrouter_classifier import classify_waste_with_openrouter
from app.ai.verifier import verify_classifications
from app.services.recycling_rules import apply_recycling_rules


def run_classification_workflow(
    user_input: str,
    usage_collector: dict | None = None,
    selected_provider: str = "all"
) -> dict:
    """Classify waste using selected AI providers."""

    if not user_input or not user_input.strip():
        raise ValueError("Waste description cannot be empty")

    cleaned_input = user_input.strip()

    if usage_collector is None:
        usage_collector = {}

    # Resolve providers at runtime so test mocks work correctly.
    providers = {
        "Gemini": classify_waste,
        "Groq": classify_waste_with_groq,
        "OpenRouter": classify_waste_with_openrouter,
    }

    provider_names = {
        "gemini": "Gemini",
        "groq": "Groq",
        "openrouter": "OpenRouter",
    }

    selected = selected_provider.strip().lower()

    if selected != "all" and selected not in provider_names:
        raise ValueError(
            "Invalid provider. Select Gemini, Groq, OpenRouter or all."
        )

    selected_names = (
        list(providers.keys())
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
            results[provider] = providers[provider](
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
        if selected == "all":
            raise RuntimeError(
                f"All AI providers failed. Errors: {errors}"
            )
        raise RuntimeError(
            f"Selected AI provider failed. Errors: {errors}"
        )

    verification_result = verify_classifications(
        gemini_result=results["Gemini"],
        groq_result=results["Groq"],
        openrouter_result=results["OpenRouter"]
    )

    # Check whether successful providers disagree on important fields.
    comparison_fields = ("category", "recyclable", "hazardous")

    disagreements = {
        field: list(dict.fromkeys(
            result.get(field)
            for result in successful_results
        ))
        for field in comparison_fields
        if len({
            result.get(field)
            for result in successful_results
        }) > 1
    }

    if disagreements:
        verification_result["verification_status"] = "needs_review"
        verification_result["verified"] = False

        if "disagreements" in verification_result:
            verification_result["disagreements"] = disagreements

    # Identify independent hazardous-waste detections.
    hazardous_providers = [
        provider
        for provider, result in results.items()
        if result is not None and result.get("hazardous") is True
    ]

    safety_override = None

    if len(hazardous_providers) >= 2:
        verification_result["verification_status"] = "needs_review"
        verification_result["verified"] = False

        hazardous_result = next(
            result for result in successful_results
            if result.get("hazardous") is True
        )

        safe_result = apply_recycling_rules(hazardous_result)

        safety_override = {
            "activated": True,
            "reason": (
                "At least two AI providers independently identified "
                "the waste as hazardous. Manual safety review is required."
            ),
            "providers_agreeing": hazardous_providers,
            "recommended_action": safe_result["recommended_action"],
            "handling_instructions": safe_result["handling_instructions"],
            "business_rule_warnings": safe_result.get(
                "business_rule_warnings", []
            )
        }

    # Determine whether a final classification can be returned.
    if safety_override is not None:
        final_classification = None

    elif len(successful_results) == 1:
        final_classification = successful_results[0]

    elif verification_result["verification_status"] == "verified":
        final_classification = successful_results[0]

    else:
        final_classification = None

    if final_classification is not None:
        final_classification = apply_recycling_rules(
            final_classification
        )

    return {
        "user_input": cleaned_input,
        "selected_provider": (
            "All Models"
            if selected == "all"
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
