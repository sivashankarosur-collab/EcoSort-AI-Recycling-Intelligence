
def apply_recycling_rules(classification: dict) -> dict:
    """
    Apply deterministic safety and recycling rules
    to an AI-generated waste classification.
    """

    result = classification.copy()
    warnings = []

    category = result.get("category", "").strip().lower()
    hazardous = result.get("hazardous", False)
    recyclable = result.get("recyclable", False)

    # Rule 1: Hazardous waste must never enter normal recycling.
    if hazardous:
        result["recyclable"] = False
        result["recommended_action"] = (
            "Keep separate from normal waste and contact an "
            "authorized hazardous waste management facility."
        )
        result["handling_instructions"] = (
            "Avoid direct contact. Use appropriate protective "
            "equipment and follow local hazardous waste guidelines."
        )
        warnings.append("Hazardous waste requires special handling.")

    # Rule 2: Batteries require special collection.
    elif category == "battery":
        result["recyclable"] = True
        result["recommended_action"] = (
            "Take batteries to an authorized battery collection "
            "or recycling centre. Do not put them in regular bins."
        )
        warnings.append("Use a dedicated battery collection point.")

    # Rule 3: Electronic waste requires authorized recycling.
    elif category in ["electronic", "e-waste"]:
        result["recommended_action"] = (
            "Send electronic waste to an authorized e-waste "
            "collection or recycling centre."
        )
        warnings.append("Do not dispose of electronic waste in regular bins.")

    # Rule 4: Non-recyclable materials need proper disposal.
    elif not recyclable:
        result["recommended_action"] = (
            "Dispose of this material through the appropriate "
            "local waste management system."
        )

    result["business_rule_warnings"] = warnings
    result["rules_applied"] = True

    return result
