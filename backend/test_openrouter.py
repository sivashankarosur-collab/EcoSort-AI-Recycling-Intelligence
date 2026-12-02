
from app.ai.config import get_openrouter_model

try:
    print("Connecting to OpenRouter...")

    model = get_openrouter_model()

    response = model.invoke(
        "Reply with: EcoSort AI OpenRouter connection successful!"
    )

    print("\nAI Response:")
    print(response.content)

    print("\nOpenRouter test completed!")

except Exception as error:
    print("\nOpenRouter connection failed!")
    print("Error:", error)
