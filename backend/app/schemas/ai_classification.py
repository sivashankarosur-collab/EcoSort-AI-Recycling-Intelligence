
from typing import Literal

from pydantic import BaseModel, Field, ConfigDict


WasteCategory = Literal[
    "Plastic",
    "Paper",
    "Cardboard",
    "Glass",
    "Metal",
    "Organic",
    "Electronic",
    "Hazardous",
    "Textile",
    "Other"
]


class AIClassification(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    material_name: str = Field(
        min_length=2,
        max_length=150
    )

    category: WasteCategory

    recyclable: bool

    hazardous: bool

    confidence_score: float = Field(
        ge=0.0,
        le=1.0
    )

    recommended_action: str = Field(
        min_length=5,
        max_length=1000
    )

    handling_instructions: str = Field(
        min_length=5,
        max_length=2000
    )

    reason: str = Field(
        min_length=5,
        max_length=1000
    )
