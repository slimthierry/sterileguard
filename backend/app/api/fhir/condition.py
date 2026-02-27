from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.database import get_db
from app.core.dependencies import get_current_user
from app.models.infection_models import InfectionCase
from app.models.user_models import User
from app.schemas.fhir_schemas import FHIRBundle, FHIRCodeableConcept, FHIRCondition, FHIRReference

router = APIRouter(prefix="/Condition", tags=["FHIR - Condition"])

STATUS_MAP = {
    "suspected": "active",
    "confirmed": "active",
    "resolved": "resolved",
    "fatal": "resolved",
}

VERIFICATION_MAP = {
    "suspected": "unconfirmed",
    "confirmed": "confirmed",
    "resolved": "confirmed",
    "fatal": "confirmed",
}


def _to_fhir_condition(case: InfectionCase) -> FHIRCondition:
    clinical_status = STATUS_MAP.get(case.status, "active")
    verification_status = VERIFICATION_MAP.get(case.status, "unconfirmed")

    coding = []
    if case.icd10_code:
        coding.append({
            "system": "http://hl7.org/fhir/sid/icd-10",
            "code": case.icd10_code,
            "display": case.infection_type,
        })

    return FHIRCondition(
        id=str(case.id),
        clinicalStatus=FHIRCodeableConcept(
            coding=[{
                "system": "http://terminology.hl7.org/CodeSystem/condition-clinical",
                "code": clinical_status,
            }],
        ),
        verificationStatus=FHIRCodeableConcept(
            coding=[{
                "system": "http://terminology.hl7.org/CodeSystem/condition-ver-status",
                "code": verification_status,
            }],
        ),
        category=[FHIRCodeableConcept(
            coding=[{
                "system": "http://terminology.hl7.org/CodeSystem/condition-category",
                "code": "encounter-diagnosis",
                "display": "Encounter Diagnosis",
            }],
        )],
        code=FHIRCodeableConcept(
            coding=coding,
            text=case.infection_type,
        ),
        subject=FHIRReference(
            reference=f"Patient/{case.patient_ipp}",
            display=case.patient_name,
        ),
        onsetDateTime=case.detection_date.isoformat() if case.detection_date else None,
        recordedDate=case.created_at.isoformat() if case.created_at else None,
        note=[{"text": case.notes}] if case.notes else [],
    )


@router.get("", response_model=FHIRBundle)
async def search_conditions(
    patient: Optional[str] = Query(None, description="Patient IPP"),
    _count: int = Query(50, alias="_count"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = select(InfectionCase)
    if patient:
        query = query.where(InfectionCase.patient_ipp == patient)
    query = query.limit(_count)

    result = await db.execute(query)
    cases = result.scalars().all()

    entries = []
    for case in cases:
        fhir_condition = _to_fhir_condition(case)
        entries.append({
            "resource": fhir_condition.model_dump(exclude_none=True),
            "fullUrl": f"Condition/{case.id}",
        })

    return FHIRBundle(
        total=len(entries),
        entry=entries,
    )


@router.get("/{condition_id}", response_model=FHIRCondition)
async def get_condition(
    condition_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(InfectionCase).where(InfectionCase.id == condition_id)
    )
    case = result.scalar_one_or_none()
    if not case:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Condition not found")

    return _to_fhir_condition(case)
