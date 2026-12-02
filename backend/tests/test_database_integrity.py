
import pytest

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import IntegrityError

from app.database.connection import Base
from app.models.entities import User, Material, Facility, WasteRecord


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


def test_foreign_keys_are_enabled(db_session):
    result = db_session.execute(
        __import__("sqlalchemy").text("PRAGMA foreign_keys")
    ).scalar()

    assert result == 1


def test_waste_record_rejects_invalid_user(db_session):
    record = WasteRecord(
        user_id=99999,
        material_id=None,
        input_type="text",
        quantity_kg=5.0
    )

    db_session.add(record)

    with pytest.raises(IntegrityError):
        db_session.commit()

    db_session.rollback()


def test_waste_record_rejects_invalid_material(db_session):
    record = WasteRecord(
        user_id=None,
        material_id=99999,
        input_type="text",
        quantity_kg=5.0
    )

    db_session.add(record)

    with pytest.raises(IntegrityError):
        db_session.commit()

    db_session.rollback()


def test_waste_record_accepts_valid_material(db_session):
    material = Material(
        name="Test Plastic",
        category="Plastic",
        recyclable=True,
        hazardous=False
    )

    db_session.add(material)
    db_session.commit()
    db_session.refresh(material)

    record = WasteRecord(
        material_id=material.id,
        input_type="text",
        quantity_kg=5.0
    )

    db_session.add(record)
    db_session.commit()

    assert record.id is not None
    assert record.material_id == material.id
