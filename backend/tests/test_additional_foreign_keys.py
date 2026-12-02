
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
    RecyclingRequest,
    AuditLog,
    AIUsage,
    AILog,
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
        email="foreignkey@example.com",
        password_hash="test_hash"
    )

    material = Material(
        name="Foreign Key Plastic",
        category="Plastic",
        recyclable=True,
        hazardous=False
    )

    facility = Facility(
        name="Foreign Key Facility",
        address="Test Address",
        city="Test City"
    )

    db.add_all([user, material, facility])
    db.flush()

    waste = WasteRecord(
        user_id=user.id,
        material_id=material.id,
        input_type="text",
        quantity_kg=5
    )

    db.add(waste)
    db.flush()

    return user, waste, facility


def test_audit_log_rejects_invalid_user(db_session):
    record = AuditLog(
        user_id=99999,
        entity_type="AI",
        action="TEST",
        details="Foreign key test"
    )

    db_session.add(record)

    with pytest.raises(IntegrityError):
        db_session.commit()

    db_session.rollback()


def test_ai_usage_rejects_invalid_user(db_session):
    record = AIUsage(
        user_id=99999,
        provider="Groq",
        model_name="test-model",
        operation="classification",
        input_tokens=10,
        output_tokens=20,
        total_tokens=30,
        estimated_cost=0.0
    )

    db_session.add(record)

    with pytest.raises(IntegrityError):
        db_session.commit()

    db_session.rollback()


def test_ai_log_rejects_invalid_waste_record(db_session):
    record = AILog(
        waste_record_id=99999,
        provider="Gemini",
        model_name="test-model",
        workflow_stage="classification"
    )

    db_session.add(record)

    with pytest.raises(IntegrityError):
        db_session.commit()

    db_session.rollback()


def test_recycling_request_rejects_invalid_approver(db_session):
    user, waste, facility = create_valid_records(db_session)

    request = RecyclingRequest(
        request_code="REQ-APPROVER-001",
        user_id=user.id,
        waste_record_id=waste.id,
        facility_id=facility.id,
        quantity_kg=5,
        approved_by=99999
    )

    db_session.add(request)

    with pytest.raises(IntegrityError):
        db_session.commit()

    db_session.rollback()
