
from app.ai.config import get_openai_model

try:
    print("Connecting to OpenAI...")

    model = get_openai_model()

    response = model.invoke("Reply with: OpenAI connection successful!")

    print("\nResponse:")
    print(response.content)

    print("\nOpenAI connection test completed!")

except Exception as error:
    print("\nOpenAI connection failed!")
    print("Error:", error)
