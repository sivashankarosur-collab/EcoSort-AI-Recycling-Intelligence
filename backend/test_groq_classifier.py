
from app.ai.groq_classifier import classify_waste_with_groq


print("===== ECOSORT AI GROQ CLASSIFICATION TEST =====")

user_input = (
    "20 kg of used plastic water bottles "
    "collected from a university campus"
)

print("\nInput:", user_input)

try:
    result = classify_waste_with_groq(user_input)

    print("\n===== GROQ CLASSIFICATION RESULT =====")

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\nGroq classification successful!")

except Exception as error:
    print("\nGROQ CLASSIFICATION FAILED")
    print("Error:", error)
