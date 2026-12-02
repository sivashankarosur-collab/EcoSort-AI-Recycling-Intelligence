
from app.schemas.ai_classification import AIClassification


def verify_classifications(
    gemini_result: dict | None = None,
    groq_result: dict | None = None,
    openrouter_result: dict | None = None
) -> dict:

    # Collect available provider results
    raw_results = {
        "Gemini": gemini_result,
        "Groq": groq_result,
        "OpenRouter": openrouter_result
    }

    validated_results = {}

    # Validate only successful provider results
    for provider, result in raw_results.items():

        if result is not None:
            validated_results[provider] = (
                AIClassification.model_validate(result).model_dump()
            )

    # Require at least one valid result
    if not validated_results:
        raise ValueError("No valid AI classification results available")

    fields_to_compare = [
        "category",
        "recyclable",
        "hazardous"
    ]

    disagreements = []
    agreement_scores = []

    total_models = len(validated_results)

    # Compare available provider results
    for field in fields_to_compare:

        values = {
            provider: result[field]
            for provider, result in validated_results.items()
        }

        counts = {}

        for value in values.values():
            counts[value] = counts.get(value, 0) + 1

        majority_count = max(counts.values())

        agreement_percentage = (
            majority_count / total_models
        ) * 100

        agreement_scores.append(agreement_percentage)

        if len(counts) > 1:
            disagreements.append({
                "field": field,
                "provider_values": values,
                "majority_agreement": agreement_percentage
            })

    overall_agreement = (
        sum(agreement_scores) / len(agreement_scores)
    )

    # At least two providers must agree unanimously
    status = (
        "verified"
        if total_models >= 2 and not disagreements
        else "needs_review"
    )

    return {
        "verification_status": status,
        "agreement_percentage": round(overall_agreement, 2),
        "providers_available": list(validated_results.keys()),
        "providers_count": total_models,
        "disagreements": disagreements,
        "gemini_result": validated_results.get("Gemini"),
        "groq_result": validated_results.get("Groq"),
        "openrouter_result": validated_results.get("OpenRouter")
    }
