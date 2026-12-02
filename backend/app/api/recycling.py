import logging
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.entities import (
    RecyclingRequest,
    WasteRecord,
    Facility,
    User,
)
from app.schemas.recycling import (
    RecyclingRequestCreate,
    RecyclingRequestStatusUpdate,
    RecyclingRequestResponse,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/recycling")


@router.post(
    "/",
    response_model=RecyclingRequestResponse,
    status_code=201,
)
def create_recycling_request(
    data: RecyclingRequestCreate,
    db: Session = Depends(get_db),
):
    waste_record = db.query(WasteRecord).filter(
        WasteRecord.id == data.waste_record_id
    ).first()

    if not waste_record:
        raise HTTPException(404, "Waste record not found")

    facility = db.query(Facility).filter(
        Facility.id == data.facility_id
    ).first()

    if not facility:
        raise HTTPException(404, "Recycling facility not found")

    if not facility.is_active:
        raise HTTPException(400, "This facility is inactive")

    if data.quantity_kg > waste_record.quantity_kg:
        raise HTTPException(
            400,
            "Request quantity cannot exceed the saved waste quantity",
        )

    if data.quantity_kg > facility.available_capacity_kg:
        raise HTTPException(
            400,
            "Facility does not have enough available capacity",
        )

    if data.user_id is not None:
        user = db.query(User).filter(User.id == data.user_id).first()
        if not user:
            raise HTTPException(404, "User not found")

    try:
        request = RecyclingRequest(
            request_code=f"RS-{uuid4().hex[:10].upper()}",
            user_id=data.user_id,
            waste_record_id=data.waste_record_id,
            facility_id=data.facility_id,
            quantity_kg=data.quantity_kg,
            status="pending",
        )

        db.add(request)
        db.commit()
        db.refresh(request)

        return request

    except Exception:
        db.rollback()
        logger.exception("Failed to create recycling request")
        raise HTTPException(500, "Unable to create recycling request")


@router.get("/", response_model=list[RecyclingRequestResponse])
def get_recycling_requests(db: Session = Depends(get_db)):
    return (
        db.query(RecyclingRequest)
        .order_by(RecyclingRequest.id.desc())
        .all()
    )


@router.get("/{request_id}", response_model=RecyclingRequestResponse)
def get_recycling_request(
    request_id: int,
    db: Session = Depends(get_db),
):
    request = db.query(RecyclingRequest).filter(
        RecyclingRequest.id == request_id
    ).first()

    if not request:
        raise HTTPException(404, "Recycling request not found")

    return request


@router.patch(
    "/{request_id}/status",
    response_model=RecyclingRequestResponse,
)
def update_recycling_request_status(
    request_id: int,
    data: RecyclingRequestStatusUpdate,
    db: Session = Depends(get_db),
):
    request = db.query(RecyclingRequest).filter(
        RecyclingRequest.id == request_id
    ).first()

    if not request:
        raise HTTPException(404, "Recycling request not found")

    try:
        request.status = data.status
        db.commit()
        db.refresh(request)
        return request

    except Exception:
        db.rollback()
        logger.exception("Failed to update recycling request")
        raise HTTPException(500, "Unable to update request status")