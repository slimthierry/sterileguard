from datetime import datetime
from typing import Optional

from sqlalchemy import select, func, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.audit_models import AuditLog
from app.schemas.audit_schemas import AuditLogListResponse, AuditLogResponse


class AuditService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def list_logs(
        self,
        skip: int = 0,
        limit: int = 50,
        user_id: Optional[int] = None,
        action: Optional[str] = None,
        entity_type: Optional[str] = None,
        date_from: Optional[datetime] = None,
        date_to: Optional[datetime] = None,
        search: Optional[str] = None,
    ) -> AuditLogListResponse:
        query = select(AuditLog)
        count_query = select(func.count(AuditLog.id))

        conditions = []
        if user_id:
            conditions.append(AuditLog.user_id == user_id)
        if action:
            conditions.append(AuditLog.action.ilike(f"%{action}%"))
        if entity_type:
            conditions.append(AuditLog.entity_type == entity_type)
        if date_from:
            conditions.append(AuditLog.timestamp >= date_from)
        if date_to:
            conditions.append(AuditLog.timestamp <= date_to)
        if search:
            conditions.append(AuditLog.action.ilike(f"%{search}%"))

        if conditions:
            query = query.where(and_(*conditions))
            count_query = count_query.where(and_(*conditions))

        total_result = await self.db.execute(count_query)
        total = total_result.scalar()

        result = await self.db.execute(
            query.order_by(AuditLog.timestamp.desc()).offset(skip).limit(limit)
        )
        logs = result.scalars().all()

        return AuditLogListResponse(
            items=[AuditLogResponse.model_validate(log) for log in logs],
            total=total,
        )
