from fastapi import APIRouter

from app.api.fhir.condition import router as condition_router
from app.api.fhir.device import router as device_router
from app.api.fhir.procedure import router as procedure_router

fhir_router = APIRouter(prefix="/api/fhir")

fhir_router.include_router(condition_router)
fhir_router.include_router(device_router)
fhir_router.include_router(procedure_router)
