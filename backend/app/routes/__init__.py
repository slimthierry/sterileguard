"""Application route aggregation."""

from fastapi import APIRouter

from app.routes.fhir import fhir_router
from app.controllers.auth import router as auth_router
from app.controllers.instruments import router as instruments_router
from app.controllers.sterilization import router as sterilization_router
from app.controllers.infections import router as infections_router
from app.controllers.surveillance import router as surveillance_router
from app.controllers.departments import router as departments_router
from app.controllers.dashboard import router as dashboard_router
from app.controllers.audit import router as audit_router

api_v1_router = APIRouter(prefix="/api/v1")
api_v1_router.include_router(auth_router)
api_v1_router.include_router(instruments_router)
api_v1_router.include_router(sterilization_router)
api_v1_router.include_router(infections_router)
api_v1_router.include_router(surveillance_router)
api_v1_router.include_router(departments_router)
api_v1_router.include_router(dashboard_router)
api_v1_router.include_router(audit_router)

# Main application router
app_router = APIRouter()
app_router.include_router(api_v1_router)
app_router.include_router(fhir_router)
