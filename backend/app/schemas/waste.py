
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, ConfigDict


class WasteRecordCreate(BaseModel):
    user_id: int | None = None
    material_id: int | None = None

    input_type: Literal["text", "image"]
    description: str | None = None
    image_path: str | None = None

    quantity_kg: float = Field(gt=0)

    classification: str | None = Field(
        default=None,
        max_length=50
    )

    confidence_score: float | None = Field(
        default=None,
        ge=0,
        le=1
    )

    verification_status: str = Field(
        default="pending",
        max_length=30
    )


class WasteRecordBatchCreate(BaseModel):
    records: list[WasteRecordCreate] = Field(
        min_length=1,
        max_length=20
    )


class WasteRecordResponse(BaseModel):
    id: int
    user_id: int | None
    material_id: int | None
    input_type: str
    description: str | None
    quantity_kg: float
    classification: str | None
    confidence_score: float | None
    verification_status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
