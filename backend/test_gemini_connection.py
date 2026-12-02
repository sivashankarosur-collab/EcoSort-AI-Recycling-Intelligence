
from app.ai.config import get_gemini_model


def main():
    try:
        print("Testing Gemini connection...", flush=True)

        model = get_gemini_model()
        response = model.invoke("Reply with only OK")

        print("Gemini response:", response.content)
        print("Gemini connection successful!")

    except Exception as error:
        print("Gemini connection failed!")
        print(type(error).__name__)
        print(error)


if __name__ == "__main__":
    main()
