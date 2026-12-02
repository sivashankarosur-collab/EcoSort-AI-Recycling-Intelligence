
from unittest.mock import patch

from app.workflows.classification_workflow import run_classification_workflow


sample_result = {
    "material_name": "Plastic water bottles",
    "category": "Plastic",
    "recyclable": True,
    "hazardous": False,
    "confidence_score": 0.95,
    "recommended_action": "Clean and send for recycling.",
    "handling_instructions": "Empty, rinse, and separate the bottles.",
    "reason": "PET plastic bottles are commonly recyclable."
}


# ==========================================
# TEST 1: PROVIDER FAILURE FALLBACK
# ==========================================

print("===== TEST 1: ECOSORT AI FALLBACK TEST =====")

with patch(
    "app.workflows.classification_workflow.classify_waste",
    side_effect=RuntimeError("Simulated Gemini failure")
), patch(
    "app.workflows.classification_workflow.classify_waste_with_groq",
    return_value=sample_result
), patch(
    "app.workflows.classification_workflow.classify_waste_with_openrouter",
    return_value=sample_result
):

    result = run_classification_workflow(
        "Used plastic water bottles"
    )

assert result["verification"]["verification_status"] == "verified"
assert result["successful_providers"] == ["Groq", "OpenRouter"]
assert result["failed_providers"] == ["Gemini"]
assert result["final_classification"] is not None

print("Verification:", result["verification"]["verification_status"])
print("Successful providers:", result["successful_providers"])
print("Failed providers:", result["failed_providers"])
print("Fallback test: PASSED")


# ==========================================
# TEST 2: HAZARDOUS SAFETY OVERRIDE
# ==========================================

print("\n===== TEST 2: HAZARDOUS SAFETY TEST =====")

groq_hazardous_result = {
    "material_name": "Contaminated plastic bottle",
    "category": "Plastic",
    "recyclable": False,
    "hazardous": True,
    "confidence_score": 0.95,
    "recommended_action": "Keep separate from normal waste.",
    "handling_instructions": "Avoid direct contact.",
    "reason": "The bottle contains toxic chemical waste."
}

openrouter_hazardous_result = {
    "material_name": "Hazardous contaminated bottle",
    "category": "Hazardous",
    "recyclable": False,
    "hazardous": True,
    "confidence_score": 0.94,
    "recommended_action": "Send to an authorized hazardous waste facility.",
    "handling_instructions": "Use appropriate protective equipment.",
    "reason": "The bottle contains hazardous substances."
}

with patch(
    "app.workflows.classification_workflow.classify_waste",
    side_effect=RuntimeError("Simulated Gemini failure")
), patch(
    "app.workflows.classification_workflow.classify_waste_with_groq",
    return_value=groq_hazardous_result
), patch(
    "app.workflows.classification_workflow.classify_waste_with_openrouter",
    return_value=openrouter_hazardous_result
):

    hazardous_result = run_classification_workflow(
        "Plastic bottle containing engine oil and toxic chemicals"
    )

# Verify the safety override
assert hazardous_result["verification"]["verification_status"] == "needs_review"
assert hazardous_result["final_classification"] is None
assert hazardous_result["safety_override"]["activated"] is True
assert hazardous_result["safety_rules_applied"] is True
assert len(hazardous_result["safety_override"]["providers_agreeing"]) >= 2

print("Verification:", hazardous_result["verification"]["verification_status"])
print("Safety override:", hazardous_result["safety_override"]["activated"])
print("Providers agreeing:", hazardous_result["safety_override"]["providers_agreeing"])
print("Recommended action:", hazardous_result["safety_override"]["recommended_action"])
print("Hazardous safety test: PASSED")


# ==========================================
# FINAL RESULT
# ==========================================

print("\n==========================================")
print("ALL WORKFLOW TESTS PASSED SUCCESSFULLY!")
print("==========================================")
