
from pydantic import BaseModel, Field, ConfigDict


class FacilityCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    address: str = Field(min_length=5)
    city: str = Field(min_length=2, max_length=100)
    contact_number: str | None = Field(default=None, max_length=20)

    capacity_kg: float = Field(default=0.0, ge=0)
    available_capacity_kg: float = Field(default=0.0, ge=0)

    verified: bool = False
    is_active: bool = True

    accepted_material_ids: list[int] = Field(default_factory=list)


class FacilityResponse(BaseModel):
    id: int
    name: str
    address: str
    city: str
    contact_number: str | None

    capacity_kg: float
    available_capacity_kg: float

    verified: bool
    is_active: bool

    model_config = ConfigDict(from_attributes=True)
