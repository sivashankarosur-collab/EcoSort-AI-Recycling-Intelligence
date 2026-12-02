from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, ConfigDict


class RecyclingRequestCreate(BaseModel):
    user_id: int | None = None
    waste_record_id: int
    facility_id: int
    quantity_kg: float = Field(gt=0)


class RecyclingRequestStatusUpdate(BaseModel):
    status: Literal["pending", "approved", "rejected", "completed"]


class RecyclingRequestResponse(BaseModel):
    id: int
    request_code: str
    user_id: int | None
    waste_record_id: int
    facility_id: int
    quantity_kg: float
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)