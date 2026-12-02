
from app.ai.classifier import classify_waste
from app.ai.groq_classifier import classify_waste_with_groq
from app.ai.verifier import verify_classifications


def main():
    print("===== ECOSORT AI MULTI-MODEL VERIFICATION =====")

    user_input = (
        "20 kg of used plastic water bottles "
        "collected from a university campus"
    )

    print("\nInput:", user_input)

    try:
        print("\nRunning Gemini AI...")
        gemini_result = classify_waste(user_input)
        print("Gemini classification completed!")

        print("\nRunning Groq AI...")
        groq_result = classify_waste_with_groq(user_input)
        print("Groq classification completed!")

        print("\nComparing AI results...")

        verification = verify_classifications(
            gemini_result,
            groq_result
        )

        print("\n===== VERIFICATION RESULT =====")
        print(
            "Verification Status:",
            verification["verification_status"]
        )
        print(
            "Agreement Percentage:",
            verification["agreement_percentage"],
            "%"
        )

        print("\nDisagreements:")

        if verification["disagreements"]:
            for item in verification["disagreements"]:
                print(item)
        else:
            print("No disagreements found!")

        print("\n===== MULTI-MODEL TEST COMPLETED =====")

    except Exception as error:
        print("\nVERIFICATION FAILED")
        print("Error:", error)


if __name__ == "__main__":
    main()
