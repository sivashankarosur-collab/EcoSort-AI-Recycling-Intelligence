
from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Boolean,
    Text,
    DateTime,
    ForeignKey,
    Table,
    UniqueConstraint,
    Index,
)

from sqlalchemy.orm import relationship

from app.database.connection import Base


# Many-to-many relationship:
# Facilities can accept multiple waste materials.
facility_materials = Table(
    "facility_materials",
    Base.metadata,
    Column("facility_id", Integer, ForeignKey("facilities.id"), primary_key=True),
    Column("material_id", Integer, ForeignKey("materials.id"), primary_key=True),
)


def current_time():
    return datetime.now(timezone.utc)


# 1. USERS TABLE
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(30), default="user", nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), default=current_time)

    waste_records = relationship("WasteRecord", back_populates="user")
    recycling_requests = relationship(
    "RecyclingRequest",
    back_populates="user",
    foreign_keys="RecyclingRequest.user_id"
)


# 2. MATERIALS TABLE
class Material(Base):
    __tablename__ = "materials"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    category = Column(String(50), nullable=False)
    recyclable = Column(Boolean, default=False)
    hazardous = Column(Boolean, default=False)
    recycling_instructions = Column(Text)
    created_at = Column(DateTime(timezone=True), default=current_time)

    waste_records = relationship("WasteRecord", back_populates="material")
    facilities = relationship(
        "Facility",
        secondary=facility_materials,
        back_populates="accepted_materials",
    )


# 3. FACILITIES TABLE
class Facility(Base):
    __tablename__ = "facilities"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    address = Column(Text, nullable=False)
    city = Column(String(100), nullable=False)
    contact_number = Column(String(20))
    capacity_kg = Column(Float, default=0.0)
    available_capacity_kg = Column(Float, default=0.0)
    verified = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), default=current_time)

    accepted_materials = relationship(
        "Material",
        secondary=facility_materials,
        back_populates="facilities",
    )

    recycling_requests = relationship(
        "RecyclingRequest",
        back_populates="facility",
    )


# 4. WASTE RECORDS TABLE
class WasteRecord(Base):
    __tablename__ = "waste_records"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    material_id = Column(Integer, ForeignKey("materials.id"), nullable=True)

    input_type = Column(String(20), nullable=False)
    description = Column(Text)
    image_path = Column(String(255))

    quantity_kg = Column(Float, nullable=False)
    classification = Column(String(50))
    confidence_score = Column(Float)
    verification_status = Column(String(30), default="pending")

    created_at = Column(DateTime(timezone=True), default=current_time)

    user = relationship("User", back_populates="waste_records")
    material = relationship("Material", back_populates="waste_records")

    recycling_requests = relationship(
        "RecyclingRequest",
        back_populates="waste_record",
    )


# 5. RECYCLING REQUESTS TABLE
class RecyclingRequest(Base):
    __tablename__ = "recycling_requests"

    id = Column(Integer, primary_key=True, index=True)
    request_code = Column(String(50), unique=True, nullable=False)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    waste_record_id = Column(
        Integer, ForeignKey("waste_records.id"), nullable=False
    )
    facility_id = Column(Integer, ForeignKey("facilities.id"), nullable=False)

    quantity_kg = Column(Float, nullable=False)
    status = Column(String(30), default="pending")
    approved_by = Column(Integer, ForeignKey("users.id"), nullable=True)

    created_at = Column(DateTime(timezone=True), default=current_time)
    updated_at = Column(DateTime(timezone=True), default=current_time)

    user = relationship(
        "User",
        back_populates="recycling_requests",
        foreign_keys=[user_id],
    )

    waste_record = relationship(
        "WasteRecord",
        back_populates="recycling_requests",
    )

    facility = relationship(
        "Facility",
        back_populates="recycling_requests",
    )


# 6. AI LOGS TABLE
class AILog(Base):
    __tablename__ = "ai_logs"

    id = Column(Integer, primary_key=True, index=True)

    waste_record_id = Column(
        Integer, ForeignKey("waste_records.id"), nullable=True
    )

    provider = Column(String(100), nullable=False)
    model_name = Column(String(100), nullable=False)
    workflow_stage = Column(String(100), nullable=False)

    prompt_version = Column(String(30))
    input_tokens = Column(Integer, default=0)
    output_tokens = Column(Integer, default=0)
    estimated_cost = Column(Float, default=0.0)

    validation_status = Column(String(30))
    verification_status = Column(String(30))
    response_summary = Column(Text)
    error_message = Column(Text)

    created_at = Column(DateTime(timezone=True), default=current_time)


# 7. AUDIT LOGS TABLE
class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)

    entity_type = Column(String(100), nullable=False)
    entity_id = Column(Integer)
    action = Column(String(100), nullable=False)
    details = Column(Text)

    created_at = Column(DateTime(timezone=True), default=current_time)


# 8. AI USAGE TABLE
class AIUsage(Base):
    __tablename__ = "ai_usage"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)

    provider = Column(String(100), nullable=False)
    model_name = Column(String(100), nullable=False)
    operation = Column(String(100))

    input_tokens = Column(Integer, default=0)
    output_tokens = Column(Integer, default=0)
    total_tokens = Column(Integer, default=0)

    estimated_cost = Column(Float, default=0.0)

    created_at = Column(DateTime(timezone=True), default=current_time)
