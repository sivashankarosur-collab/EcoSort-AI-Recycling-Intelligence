
import pytest

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import IntegrityError

from app.database.connection import Base
from app.models.entities import (
    User,
    Material,
    Facility,
    WasteRecord,
    RecyclingRequest
)


@pytest.fixture
def db_session():
    test_engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False}
    )

    @event.listens_for(test_engine, "connect")
    def enable_foreign_keys(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    Base.metadata.create_all(bind=test_engine)

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine
    )

    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=test_engine)
        test_engine.dispose()


def create_valid_records(db):
    user = User(
        name="Test User",
        email="test@example.com",
        password_hash="test_hash"
    )

    material = Material(
        name="Test Plastic",
        category="Plastic",
        recyclable=True,
        hazardous=False
    )

    facility = Facility(
        name="Test Recycling Centre",
        address="Test Address",
        city="Test City",
        capacity_kg=1000,
        available_capacity_kg=500,
        verified=True
    )

    db.add_all([user, material, facility])
    db.flush()

    waste_record = WasteRecord(
        user_id=user.id,
        material_id=material.id,
        input_type="text",
        description="Plastic bottles",
        quantity_kg=10
    )

    db.add(waste_record)
    db.flush()

    return user, waste_record, facility


def test_recycling_request_accepts_valid_relationships(db_session):
    user, waste_record, facility = create_valid_records(db_session)

    request = RecyclingRequest(
        request_code="REQ-TEST-001",
        user_id=user.id,
        waste_record_id=waste_record.id,
        facility_id=facility.id,
        quantity_kg=10
    )

    db_session.add(request)
    db_session.commit()
    db_session.refresh(request)

    assert request.id is not None
    assert request.user.id == user.id
    assert request.waste_record.id == waste_record.id
    assert request.facility.id == facility.id


def test_recycling_request_rejects_invalid_user(db_session):
    user, waste_record, facility = create_valid_records(db_session)

    request = RecyclingRequest(
        request_code="REQ-TEST-002",
        user_id=99999,
        waste_record_id=waste_record.id,
        facility_id=facility.id,
        quantity_kg=10
    )

    db_session.add(request)

    with pytest.raises(IntegrityError):
        db_session.commit()

    db_session.rollback()


def test_recycling_request_rejects_invalid_waste_record(db_session):
    user, waste_record, facility = create_valid_records(db_session)

    request = RecyclingRequest(
        request_code="REQ-TEST-003",
        user_id=user.id,
        waste_record_id=99999,
        facility_id=facility.id,
        quantity_kg=10
    )

    db_session.add(request)

    with pytest.raises(IntegrityError):
        db_session.commit()

    db_session.rollback()


def test_recycling_request_rejects_invalid_facility(db_session):
    user, waste_record, facility = create_valid_records(db_session)

    request = RecyclingRequest(
        request_code="REQ-TEST-004",
        user_id=user.id,
        waste_record_id=waste_record.id,
        facility_id=99999,
        quantity_kg=10
    )

    db_session.add(request)

    with pytest.raises(IntegrityError):
        db_session.commit()

    db_session.rollback()
