
from pydantic import BaseModel, Field, ConfigDict


class MaterialCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    category: str = Field(min_length=2, max_length=50)
    recyclable: bool = False
    hazardous: bool = False
    recycling_instructions: str | None = None


class MaterialResponse(MaterialCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)
