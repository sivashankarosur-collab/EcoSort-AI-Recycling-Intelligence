
import pytest

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker

from app.database.connection import Base
from app.models.entities import Material, Facility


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


def create_material(name, category):
    return Material(
        name=name,
        category=category,
        recyclable=True,
        hazardous=False
    )


def create_facility(name):
    return Facility(
        name=name,
        address="Test Address",
        city="Test City",
        capacity_kg=1000,
        available_capacity_kg=500,
        verified=True
    )


def test_facility_accepts_multiple_materials(db_session):
    facility = create_facility("Green Recycling Centre")

    plastic = create_material("Plastic", "Plastic")
    paper = create_material("Paper", "Paper")
    glass = create_material("Glass", "Glass")

    facility.accepted_materials.extend([plastic, paper, glass])

    db_session.add(facility)
    db_session.commit()
    db_session.refresh(facility)

    assert len(facility.accepted_materials) == 3

    material_names = {
        material.name for material in facility.accepted_materials
    }

    assert material_names == {"Plastic", "Paper", "Glass"}


def test_material_accepted_by_multiple_facilities(db_session):
    material = create_material("Plastic", "Plastic")

    facility_one = create_facility("Centre One")
    facility_two = create_facility("Centre Two")

    material.facilities.extend([facility_one, facility_two])

    db_session.add(material)
    db_session.commit()
    db_session.refresh(material)

    assert len(material.facilities) == 2

    facility_names = {
        facility.name for facility in material.facilities
    }

    assert facility_names == {"Centre One", "Centre Two"}


def test_association_table_persists_relationships(db_session):
    facility = create_facility("Eco Recovery Centre")
    material = create_material("Cardboard", "Cardboard")

    facility.accepted_materials.append(material)

    db_session.add(facility)
    db_session.commit()

    db_session.expire_all()

    saved_facility = (
        db_session.query(Facility)
        .filter_by(name="Eco Recovery Centre")
        .first()
    )

    assert saved_facility is not None
    assert len(saved_facility.accepted_materials) == 1
    assert saved_facility.accepted_materials[0].name == "Cardboard"


def test_facility_without_materials_is_valid(db_session):
    facility = create_facility("New Recycling Centre")

    db_session.add(facility)
    db_session.commit()

    assert facility.id is not None
    assert facility.accepted_materials == []
