from typing import Any, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.audit_models import AuditLog


async def create_audit_log(
    db: AsyncSession,
    user_id: Optional[int],
    action: str,
    entity_type: str,
    entity_id: Optional[int | str] = None,
    details: Optional[dict[str, Any]] = None,
    ip_address: Optional[str] = None,
) -> AuditLog:
    audit_log = AuditLog(
        user_id=user_id,
        action=action,
        entity_type=entity_type,
        entity_id=str(entity_id) if entity_id else None,
        details=details or {},
        ip_address=ip_address,
    )
    db.add(audit_log)
    await db.flush()
    return audit_log
