
from app.ai.openrouter_classifier import classify_waste_with_openrouter

waste_input = "20 kg of used plastic water bottles collected from a university campus"

try:
    print("===== ECOSORT AI OPENROUTER CLASSIFICATION =====")
    print("Input:", waste_input)

    result = classify_waste_with_openrouter(waste_input)

    print("\n===== CLASSIFICATION RESULT =====")

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\nOpenRouter classification successful!")

except Exception as error:
    print("\nClassification failed!")
    print("Error:", error)
