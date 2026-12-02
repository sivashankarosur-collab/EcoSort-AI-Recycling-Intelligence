
from app.ai.openrouter_classifier import classify_waste_with_openrouter

waste_input = "20 kg of used plastic water bottles from a university campus"

try:
    print("===== OPENROUTER PYDANTIC VALIDATION TEST =====")

    result = classify_waste_with_openrouter(waste_input)

    print("\nValidated Classification:")

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\nOpenRouter Pydantic validation successful!")

except Exception as error:
    print("\nValidation failed!")
    print("Error:", error)
