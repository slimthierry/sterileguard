from fastapi import APIRouter

from app.api.v1.auth import router as auth_router
from app.api.v1.instruments import router as instruments_router
from app.api.v1.sterilization import router as sterilization_router
from app.api.v1.infections import router as infections_router
from app.api.v1.surveillance import router as surveillance_router
from app.api.v1.departments import router as departments_router
from app.api.v1.dashboard import router as dashboard_router
from app.api.v1.audit import router as audit_router

api_v1_router = APIRouter(prefix="/api/v1")

api_v1_router.include_router(auth_router)
api_v1_router.include_router(instruments_router)
api_v1_router.include_router(sterilization_router)
api_v1_router.include_router(infections_router)
api_v1_router.include_router(surveillance_router)
api_v1_router.include_router(departments_router)
api_v1_router.include_router(dashboard_router)
api_v1_router.include_router(audit_router)
