
from app.services.recycling_rules import apply_recycling_rules


print("===== ECOSORT AI BUSINESS RULES TEST =====")

# Test 1: Normal recyclable plastic
plastic = {
    "category": "Plastic",
    "recyclable": True,
    "hazardous": False,
    "recommended_action": "Recycle plastic bottles.",
    "handling_instructions": "Clean the bottles."
}

# Test 2: Hazardous waste
hazardous = {
    "category": "Chemical",
    "recyclable": True,
    "hazardous": True,
    "recommended_action": "Recycle it.",
    "handling_instructions": "Handle carefully."
}

# Test 3: Battery waste
battery = {
    "category": "Battery",
    "recyclable": False,
    "hazardous": False,
    "recommended_action": "Throw it away.",
    "handling_instructions": "Handle carefully."
}

tests = {
    "Plastic": plastic,
    "Hazardous waste": hazardous,
    "Battery": battery
}

for name, data in tests.items():
    result = apply_recycling_rules(data)

    print(f"\n--- {name} ---")
    print("Recyclable:", result["recyclable"])
    print("Action:", result["recommended_action"])
    print("Warnings:", result["business_rule_warnings"])
    print("Rules applied:", result["rules_applied"])

print("\nBusiness rules test completed!")
