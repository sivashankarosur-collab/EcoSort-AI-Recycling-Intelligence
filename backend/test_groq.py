
from app.ai.config import get_groq_model


print("===== ECOSORT AI GROQ CONNECTION TEST =====")

try:
    model = get_groq_model()

    response = model.invoke(
        "Reply with exactly: Groq connection successful!"
    )

    print("\n===== GROQ AI RESPONSE =====")
    print(response.content)

    print("\nGroq connection successful!")

except Exception as error:
    print("\nGROQ CONNECTION FAILED")
    print("Error:", error)
