
from app.models.entities import AuditLog


def create_audit_log(
    db,
    entity_type: str,
    action: str,
    details: str,
    entity_id: int | None = None,
    user_id: int | None = None
):
    """
    Store an application event in the audit_logs table.
    """

    if not entity_type or not entity_type.strip():
        raise ValueError("Entity type cannot be empty.")

    if not action or not action.strip():
        raise ValueError("Audit action cannot be empty.")

    audit_record = AuditLog(
        user_id=user_id,
        entity_type=entity_type.strip(),
        entity_id=entity_id,
        action=action.strip(),
        details=details
    )

    try:
        db.add(audit_record)
        db.commit()
        db.refresh(audit_record)
        return audit_record

    except Exception:
        db.rollback()
        raise
