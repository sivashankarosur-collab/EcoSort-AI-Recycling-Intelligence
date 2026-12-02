
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.connection import get_db
from app.models.entities import Facility, Material
from app.schemas.facility import FacilityCreate, FacilityResponse


router = APIRouter(prefix="/facilities")


@router.post(
    "/",
    response_model=FacilityResponse,
    status_code=201
)
def create_facility(
    data: FacilityCreate,
    db: Session = Depends(get_db)
):
    if data.available_capacity_kg > data.capacity_kg:
        raise HTTPException(
            status_code=400,
            detail="Available capacity cannot exceed total capacity"
        )

    facility_data = data.model_dump(
        exclude={"accepted_material_ids"}
    )

    facility = Facility(**facility_data)

    material_ids = set(data.accepted_material_ids)

    if material_ids:
        materials = db.query(Material).filter(
            Material.id.in_(material_ids)
        ).all()

        found_ids = {material.id for material in materials}

        if found_ids != material_ids:
            raise HTTPException(
                status_code=404,
                detail="One or more accepted material IDs were not found"
            )

        facility.accepted_materials = materials

    try:
        db.add(facility)
        db.commit()
        db.refresh(facility)

        return facility

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Facility could not be created because of a database constraint"
        )

    except Exception:
        db.rollback()
        raise


@router.get(
    "/",
    response_model=list[FacilityResponse]
)
def get_facilities(db: Session = Depends(get_db)):
    return db.query(Facility).order_by(
        Facility.id
    ).all()


@router.get(
    "/{facility_id}",
    response_model=FacilityResponse
)
def get_facility(
    facility_id: int,
    db: Session = Depends(get_db)
):
    facility = db.query(Facility).filter(
        Facility.id == facility_id
    ).first()

    if not facility:
        raise HTTPException(
            status_code=404,
            detail="Facility not found"
        )

    return facility
