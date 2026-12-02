
from app.ai.config import get_gemini_model

try:
    print("Testing short Gemini classification...", flush=True)

    model = get_gemini_model()

    response = model.invoke(
        'Classify "used plastic water bottles". '
        'Return JSON with material_name, category, '
        'recyclable, hazardous, and confidence_score.'
    )

    print("\nGemini response:")
    print(response.content)

    print("\nShort classification test successful!")

except Exception as error:
    print("\nTest failed!")
    print(type(error).__name__)
    print(error)
