from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.database import get_db
from app.auth.dependencies import get_current_user
from app.models.instrument_models import Instrument
from app.models.user_models import User
from app.schemas.fhir_schemas import FHIRBundle, FHIRCodeableConcept, FHIRDevice

router = APIRouter(prefix="/Device", tags=["FHIR - Device"])

STATUS_MAP = {
    "available": "active",
    "in_use": "active",
    "in_sterilization": "active",
    "maintenance": "inactive",
    "retired": "entered-in-error",
}


def _to_fhir_device(instrument: Instrument) -> FHIRDevice:
    fhir_status = STATUS_MAP.get(instrument.status, "active")

    return FHIRDevice(
        id=str(instrument.id),
        status=fhir_status,
        deviceName=[{
            "name": instrument.name,
            "type": "user-friendly-name",
        }],
        type=FHIRCodeableConcept(
            coding=[{
                "system": "http://sterileguard.local/instrument-type",
                "code": instrument.type,
                "display": instrument.type.replace("_", " ").title(),
            }],
            text=instrument.type,
        ),
        serialNumber=instrument.code,
        property=[
            {
                "type": {"text": "sterilization_cycle_count"},
                "valueQuantity": {"value": instrument.sterilization_cycle_count},
            },
            {
                "type": {"text": "max_sterilization_cycles"},
                "valueQuantity": {"value": instrument.max_sterilization_cycles},
            },
        ],
    )


@router.get("", response_model=FHIRBundle)
async def search_devices(
    type: Optional[str] = None,
    status: Optional[str] = None,
    _count: int = Query(50, alias="_count"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = select(Instrument)
    if type:
        query = query.where(Instrument.type == type)
    if status:
        query = query.where(Instrument.status == status)
    query = query.limit(_count)

    result = await db.execute(query)
    instruments = result.scalars().all()

    entries = []
    for instrument in instruments:
        fhir_device = _to_fhir_device(instrument)
        entries.append({
            "resource": fhir_device.model_dump(exclude_none=True),
            "fullUrl": f"Device/{instrument.id}",
        })

    return FHIRBundle(
        total=len(entries),
        entry=entries,
    )


@router.get("/{device_id}", response_model=FHIRDevice)
async def get_device(
    device_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(Instrument).where(Instrument.id == device_id)
    )
    instrument = result.scalar_one_or_none()
    if not instrument:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Device not found")

    return _to_fhir_device(instrument)
