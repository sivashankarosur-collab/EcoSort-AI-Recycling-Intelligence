
from app.ai.classifier import classify_waste

print("\n===== ECOSORT AI CLASSIFICATION TEST =====")

try:
    waste_description = (
        "20 kg of used plastic water bottles "
        "collected from a university campus"
    )

    print("\nInput:", waste_description)

    result = classify_waste(waste_description)

    print("\n===== AI CLASSIFICATION RESULT =====")

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\nGemini classification successful!")

except Exception as error:
    print("\nAI CLASSIFICATION FAILED")
    print("Error:", error)
