
from app.ai.classifier import classify_waste

waste_input = "20 kg of used plastic water bottles from a university campus"

try:
    print("===== GEMINI PYDANTIC VALIDATION TEST =====")

    result = classify_waste(waste_input)

    print("\nValidated Classification:")

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\nGemini Pydantic validation successful!")

except Exception as error:
    print("\nValidation failed!")
    print("Error:", error)
