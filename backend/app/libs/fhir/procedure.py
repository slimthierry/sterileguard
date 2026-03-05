from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.database import get_db
from app.auth.dependencies import get_current_user
from app.models.sterilization_models import SterilizationCycle, SterilizationCycleInstrument
from app.models.user_models import User
from app.schemas.fhir_schemas import (
    FHIRBundle,
    FHIRCodeableConcept,
    FHIRPeriod,
    FHIRProcedure,
    FHIRReference,
)

router = APIRouter(prefix="/Procedure", tags=["FHIR - Procedure"])

STATUS_MAP = {
    "in_progress": "in-progress",
    "completed": "completed",
    "validated": "completed",
    "failed": "stopped",
}


async def _to_fhir_procedure(cycle: SterilizationCycle, db: AsyncSession) -> FHIRProcedure:
    fhir_status = STATUS_MAP.get(cycle.status, "unknown")

    links_result = await db.execute(
        select(SterilizationCycleInstrument.instrument_id).where(
            SterilizationCycleInstrument.cycle_id == cycle.id
        )
    )
    instrument_ids = [row[0] for row in links_result.all()]

    outcome_text = None
    if cycle.status == "validated":
        outcome_text = "Sterilization successful"
    elif cycle.status == "failed":
        outcome_text = "Sterilization failed"

    return FHIRProcedure(
        id=str(cycle.id),
        status=fhir_status,
        category=FHIRCodeableConcept(
            coding=[{
                "system": "http://sterileguard.local/procedure-category",
                "code": "sterilization",
                "display": "Sterilization",
            }],
        ),
        code=FHIRCodeableConcept(
            coding=[{
                "system": "http://sterileguard.local/sterilization-type",
                "code": cycle.cycle_type,
                "display": cycle.cycle_type.replace("_", " ").title(),
            }],
            text=f"Sterilization - {cycle.cycle_type}",
        ),
        performedPeriod=FHIRPeriod(
            start=cycle.started_at.isoformat() if cycle.started_at else None,
            end=cycle.completed_at.isoformat() if cycle.completed_at else None,
        ),
        performer=[{
            "actor": {
                "reference": f"Practitioner/{cycle.operator_id}",
            },
        }],
        usedReference=[
            FHIRReference(reference=f"Device/{iid}")
            for iid in instrument_ids
        ],
        outcome=FHIRCodeableConcept(
            coding=[{
                "system": "http://sterileguard.local/outcome",
                "code": cycle.status,
            }],
            text=outcome_text,
        ) if outcome_text else None,
        note=[
            {"text": f"Batch: {cycle.batch_number}"},
            {"text": f"Temperature: {cycle.temperature_celsius}C, Pressure: {cycle.pressure_bar}bar"},
            {"text": f"Duration: {cycle.duration_minutes}min"},
        ],
    )


@router.get("", response_model=FHIRBundle)
async def search_procedures(
    status: Optional[str] = None,
    _count: int = Query(50, alias="_count"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = select(SterilizationCycle)
    if status:
        query = query.where(SterilizationCycle.status == status)
    query = query.order_by(SterilizationCycle.started_at.desc()).limit(_count)

    result = await db.execute(query)
    cycles = result.scalars().all()

    entries = []
    for cycle in cycles:
        fhir_procedure = await _to_fhir_procedure(cycle, db)
        entries.append({
            "resource": fhir_procedure.model_dump(exclude_none=True),
            "fullUrl": f"Procedure/{cycle.id}",
        })

    return FHIRBundle(
        total=len(entries),
        entry=entries,
    )


@router.get("/{procedure_id}", response_model=FHIRProcedure)
async def get_procedure(
    procedure_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(SterilizationCycle).where(SterilizationCycle.id == procedure_id)
    )
    cycle = result.scalar_one_or_none()
    if not cycle:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Procedure not found")

    return await _to_fhir_procedure(cycle, db)
