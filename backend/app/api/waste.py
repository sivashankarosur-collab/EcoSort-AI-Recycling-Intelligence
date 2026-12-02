
import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.entities import WasteRecord, Material, User
from app.schemas.waste import (
    WasteRecordCreate,
    WasteRecordBatchCreate,
    WasteRecordResponse,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/waste")


def validate_references(data: WasteRecordCreate, db: Session):
    if data.material_id is not None:
        material = db.query(Material).filter(
            Material.id == data.material_id
        ).first()

        if not material:
            raise HTTPException(
                status_code=404,
                detail=f"Material {data.material_id} not found"
            )

    if data.user_id is not None:
        user = db.query(User).filter(
            User.id == data.user_id
        ).first()

        if not user:
            raise HTTPException(
                status_code=404,
                detail=f"User {data.user_id} not found"
            )


@router.post(
    "/",
    response_model=WasteRecordResponse,
    status_code=201
)
def create_waste_record(
    data: WasteRecordCreate,
    db: Session = Depends(get_db)
):
    validate_references(data, db)

    try:
        record = WasteRecord(**data.model_dump())

        db.add(record)
        db.commit()
        db.refresh(record)

        return record

    except Exception:
        db.rollback()
        logger.exception("Failed to create waste record")

        raise HTTPException(
            status_code=500,
            detail="Unable to save waste record."
        )


@router.post(
    "/bulk",
    response_model=list[WasteRecordResponse],
    status_code=201
)
def create_waste_records_bulk(
    data: WasteRecordBatchCreate,
    db: Session = Depends(get_db)
):
    try:
        # Validate all references before saving anything.
        for item in data.records:
            validate_references(item, db)

        records = [
            WasteRecord(**item.model_dump())
            for item in data.records
        ]

        db.add_all(records)
        db.commit()

        for record in records:
            db.refresh(record)

        return records

    except HTTPException:
        db.rollback()
        raise

    except Exception:
        db.rollback()
        logger.exception("Failed to create bulk waste records")

        raise HTTPException(
            status_code=500,
            detail="Unable to save waste records."
        )


@router.get(
    "/",
    response_model=list[WasteRecordResponse]
)
def get_waste_records(
    db: Session = Depends(get_db)
):
    return db.query(WasteRecord).order_by(
        WasteRecord.id.desc()
    ).all()


@router.get(
    "/{record_id}",
    response_model=WasteRecordResponse
)
def get_waste_record(
    record_id: int,
    db: Session = Depends(get_db)
):
    record = db.query(WasteRecord).filter(
        WasteRecord.id == record_id
    ).first()

    if not record:
        raise HTTPException(
            status_code=404,
            detail="Waste record not found"
        )

    return record
