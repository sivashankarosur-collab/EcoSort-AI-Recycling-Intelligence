
from app.database.connection import SessionLocal
from app.services.usage_tracker import track_ai_usage
from app.models.entities import AIUsage

print("===== ECOSORT AI USAGE TRACKER TEST =====")

db = SessionLocal()

try:
    usage = track_ai_usage(
        db=db,
        provider="Gemini",
        model_name="gemini-3.6-flash",
        operation="waste_classification",
        input_tokens=100,
        output_tokens=150,
        estimated_cost=0.0
    )

    print("\nUsage record saved successfully!")
    print("Record ID:", usage.id)
    print("Provider:", usage.provider)
    print("Model:", usage.model_name)
    print("Input tokens:", usage.input_tokens)
    print("Output tokens:", usage.output_tokens)
    print("Total tokens:", usage.total_tokens)
    print("Estimated cost:", usage.estimated_cost)

    print("\nTotal usage records:", db.query(AIUsage).count())

except Exception as error:
    db.rollback()
    print("\nUsage tracking failed!")
    print("Error:", error)

finally:
    db.close()
