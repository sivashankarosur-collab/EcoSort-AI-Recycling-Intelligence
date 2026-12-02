
import logging
from typing import Literal

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.services.usage_tracker import (
    track_ai_usage,
    get_usage_summary,
    get_provider_cost,
)
from app.services.budget_manager import check_monthly_budget
from app.services.audit_logger import create_audit_log
from app.utils.input_security import validate_waste_input
from app.workflows.classification_workflow import run_classification_workflow
from app.ai.image_classifier import classify_waste_image


router = APIRouter(prefix="/ai", tags=["AI Classification"])
logger = logging.getLogger(__name__)


class WasteClassificationRequest(BaseModel):
    description: str = Field(min_length=3, max_length=1000)
    provider: Literal["all", "gemini", "groq", "openrouter"] = "all"


def check_budget(
    db: Session,
    estimated_request_cost: float = 0.0
) -> None:
    """Check the monthly AI budget before making an AI request."""

    budget = check_monthly_budget(
        db,
        estimated_request_cost=estimated_request_cost
    )

    if not budget.get("allowed", False):
        create_audit_log(
            db=db,
            entity_type="AI",
            action="AI_BUDGET_EXCEEDED",
            details="AI request blocked because the monthly budget was exceeded.",
        )

        raise HTTPException(
            status_code=429,
            detail={
                "message": "Monthly AI budget exceeded.",
                "budget": budget,
            },
        )


def normalize_provider_name(provider: str) -> str:
    """Normalize provider names for usage and pricing."""

    names = {
        "gemini": "Gemini",
        "groq": "Groq",
        "openrouter": "OpenRouter",
    }

    return names.get(provider.lower(), provider)


def save_provider_usage(
    db: Session,
    usage_metadata: dict,
    operation: str,
) -> None:
    """Save token usage for each AI provider."""

    if not usage_metadata:
        return

    for provider, usage in usage_metadata.items():
        if not isinstance(usage, dict):
            continue

        input_tokens = int(usage.get("input_tokens", 0) or 0)
        output_tokens = int(usage.get("output_tokens", 0) or 0)

        if input_tokens + output_tokens <= 0:
            continue

        provider_name = normalize_provider_name(provider)
        model_name = usage.get("model_name", "unknown")

        cost = get_provider_cost(
            provider=provider_name,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
        )

        track_ai_usage(
            db=db,
            provider=provider_name,
            model_name=model_name,
            operation=operation,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            estimated_cost=cost,
        )


@router.post("/classify")
def classify_waste(
    request: WasteClassificationRequest,
    db: Session = Depends(get_db),
):
    """Classify waste using all providers or a selected provider."""

    try:
        safe_description = validate_waste_input(request.description)

        check_budget(db, estimated_request_cost=0.0)

        usage_metadata = {}

        result = run_classification_workflow(
            user_input=safe_description,
            usage_collector=usage_metadata,
            selected_provider=request.provider,
        )

        save_provider_usage(
            db=db,
            usage_metadata=usage_metadata,
            operation="text_classification",
        )

        create_audit_log(
            db=db,
            entity_type="AI",
            action="AI_TEXT_CLASSIFICATION",
            details=(
                f"Provider: {request.provider}; "
                f"Successful: {result.get('successful_providers', [])}; "
                f"Failed: {result.get('failed_providers', [])}"
            ),
        )

        return {
            "success": True,
            "message": "Waste classification completed successfully.",
            "data": result,
        }

    except HTTPException:
        raise

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    except RuntimeError as exc:
        logger.exception("AI classification failed")
        raise HTTPException(status_code=503, detail=str(exc))

    except Exception:
        logger.exception("Unexpected text classification error")
        raise HTTPException(
            status_code=500,
            detail="Text classification failed. Check backend logs.",
        )


@router.post("/classify-image")
async def classify_image(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    """Classify an uploaded image using the configured Groq vision model."""

    try:
        check_budget(db)

        image_bytes = await file.read()

        if not image_bytes:
            raise HTTPException(
                status_code=400,
                detail="Uploaded image is empty.",
            )

        if len(image_bytes) > 8 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="Image must be smaller than 8 MB.",
            )

        usage_metadata = {}

        result = classify_waste_image(
            image_bytes=image_bytes,
            mime_type=file.content_type or "image/jpeg",
            usage_collector=usage_metadata,
        )

        save_provider_usage(
            db=db,
            usage_metadata=usage_metadata,
            operation="image_classification",
        )

        create_audit_log(
            db=db,
            entity_type="AI",
            action="GROQ_IMAGE_CLASSIFICATION",
            details=f"Filename: {file.filename or 'uploaded_image'}",
        )

        return {
            "success": True,
            "message": "Image classification completed successfully.",
            "filename": file.filename,
            "data": result,
        }

    except HTTPException:
        raise

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    except RuntimeError as exc:
        logger.exception("Image classification failed")
        raise HTTPException(status_code=503, detail=str(exc))

    except Exception:
        logger.exception("Unexpected image classification error")
        raise HTTPException(
            status_code=500,
            detail="Image classification failed. Check backend logs.",
        )

    finally:
        await file.close()


@router.get("/usage")
def get_ai_usage(db: Session = Depends(get_db)):
    """Return AI usage and token statistics."""

    try:
        usage_data = get_usage_summary(db)

        return {
            "success": True,
            "data": usage_data
        }

    except Exception:
        logger.exception("Could not retrieve AI usage")
        raise HTTPException(
            status_code=500,
            detail="Could not retrieve AI usage statistics.",
        )
