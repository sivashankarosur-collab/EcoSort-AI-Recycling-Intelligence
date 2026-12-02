
from app.workflows.classification_workflow import run_classification_workflow

waste_input = "20 kg of used plastic water bottles from a university campus"

try:
    print("===== ECOSORT AI WORKFLOW TEST =====")

    # Collect token usage from all AI providers
    usage_metadata = {}

    result = run_classification_workflow(
        waste_input,
        usage_collector=usage_metadata
    )

    print("\n===== WORKFLOW SUMMARY =====")
    print("Verification:", result["verification"]["verification_status"])
    print("Agreement:", result["verification"]["agreement_percentage"], "%")
    print("Successful providers:", result["successful_providers"])
    print("Failed providers:", result["failed_providers"])
    print("Business rules applied:", result["business_rules_applied"])

    print("\n===== FINAL CLASSIFICATION =====")
    print(result["final_classification"])

    # Display token usage
    print("\n===== AI PROVIDER TOKEN USAGE =====")

    if usage_metadata:
        for provider, usage in usage_metadata.items():
            print(f"\nProvider: {provider}")
            print("Input tokens:", usage["input_tokens"])
            print("Output tokens:", usage["output_tokens"])
            print("Total tokens:", usage["total_tokens"])
            print("Model:", usage["model_name"])
    else:
        print("No token usage metadata available.")

    print("\n===== TEST RESULT =====")
    print("EcoSort AI workflow completed successfully!")

except Exception as error:
    print("\nWorkflow failed!")
    print("Error:", error)
