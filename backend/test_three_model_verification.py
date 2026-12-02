
from app.ai.classifier import classify_waste
from app.ai.groq_classifier import classify_waste_with_groq
from app.ai.openrouter_classifier import classify_waste_with_openrouter
from app.ai.verifier import verify_classifications


def main():
    waste_input = (
        "20 kg of used plastic water bottles "
        "from a university campus"
    )

    try:
        print("===== THREE MODEL VERIFICATION TEST =====")

        print("\n1. Running Gemini...")
        gemini_result = classify_waste(waste_input)

        print("\n2. Running Groq...")
        groq_result = classify_waste_with_groq(waste_input)

        print("\n3. Running OpenRouter...")
        openrouter_result = classify_waste_with_openrouter(waste_input)

        print("\n4. Verifying all three models...")

        verification = verify_classifications(
            gemini_result,
            groq_result,
            openrouter_result
        )

        print("\n===== VERIFICATION RESULT =====")
        print("Status:", verification["verification_status"])
        print("Agreement:", verification["agreement_percentage"], "%")
        print("Disagreements:", verification["disagreements"])

        print("\nThree-model verification test completed!")

    except Exception as error:
        print("\nVerification failed!")
        print("Error:", error)


if __name__ == "__main__":
    main()
