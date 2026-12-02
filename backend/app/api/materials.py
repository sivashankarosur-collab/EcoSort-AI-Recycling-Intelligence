
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.connection import get_db
from app.models.entities import Material
from app.schemas.material import MaterialCreate, MaterialResponse


# Router tags are defined centrally in main.py
router = APIRouter(prefix="/materials")


@router.post(
    "/",
    response_model=MaterialResponse,
    status_code=201
)
def create_material(
    data: MaterialCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(Material).filter(
        Material.name == data.name
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Material already exists"
        )

    material = Material(**data.model_dump())

    try:
        db.add(material)
        db.commit()
        db.refresh(material)

        return material

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Material already exists or violates a database constraint"
        )

    except Exception:
        db.rollback()
        raise


@router.get(
    "/",
    response_model=list[MaterialResponse]
)
def get_materials(db: Session = Depends(get_db)):
    return db.query(Material).order_by(
        Material.id
    ).all()


@router.get(
    "/{material_id}",
    response_model=MaterialResponse
)
def get_material(
    material_id: int,
    db: Session = Depends(get_db)
):
    material = db.query(Material).filter(
        Material.id == material_id
    ).first()

    if not material:
        raise HTTPException(
            status_code=404,
            detail="Material not found"
        )

    return material
