
from pydantic import ValidationError
from app.schemas.ai_classification import AIClassification

print("===== ECOSORT AI PYDANTIC VALIDATION TEST =====")

# Test 1: Valid AI classification
valid_data = {
    "material_name": "Plastic water bottles (PET)",
    "category": "Plastic",
    "recyclable": True,
    "hazardous": False,
    "confidence_score": 0.95,
    "recommended_action": "Send bottles to a plastic recycling facility.",
    "handling_instructions": "Empty, rinse and store bottles in a dry area.",
    "reason": "PET plastic is commonly recyclable."
}

try:
    result = AIClassification(**valid_data)
    print("\nTEST 1: Valid data")
    print("PASSED!")
    print(result.model_dump())

except ValidationError as error:
    print("FAILED:", error)


# Test 2: Invalid confidence score
invalid_data = valid_data.copy()
invalid_data["confidence_score"] = 1.5

try:
    AIClassification(**invalid_data)
    print("\nTEST 2: Invalid confidence")
    print("FAILED: Invalid data was accepted!")

except ValidationError:
    print("\nTEST 2: Invalid confidence")
    print("PASSED: Invalid score rejected!")


# Test 3: Invalid Boolean value
invalid_data = valid_data.copy()
invalid_data["recyclable"] = "maybe"

try:
    AIClassification(**invalid_data)
    print("\nTEST 3: Invalid Boolean")
    print("FAILED: Invalid data was accepted!")

except ValidationError:
    print("\nTEST 3: Invalid Boolean")
    print("PASSED: Invalid Boolean rejected!")


print("\n===== VALIDATION TEST COMPLETED =====")
