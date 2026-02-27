from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel


class FHIRReference(BaseModel):
    reference: str
    display: Optional[str] = None


class FHIRCodeableConcept(BaseModel):
    coding: list[dict[str, str]]
    text: Optional[str] = None


class FHIRPeriod(BaseModel):
    start: Optional[str] = None
    end: Optional[str] = None


class FHIRCondition(BaseModel):
    """FHIR Condition resource for infection cases."""
    resourceType: str = "Condition"
    id: Optional[str] = None
    clinicalStatus: FHIRCodeableConcept
    verificationStatus: FHIRCodeableConcept
    category: list[FHIRCodeableConcept] = []
    code: FHIRCodeableConcept
    subject: FHIRReference
    onsetDateTime: Optional[str] = None
    recordedDate: Optional[str] = None
    note: list[dict[str, str]] = []


class FHIRDevice(BaseModel):
    """FHIR Device resource for instruments."""
    resourceType: str = "Device"
    id: Optional[str] = None
    status: str
    deviceName: list[dict[str, str]] = []
    type: Optional[FHIRCodeableConcept] = None
    serialNumber: Optional[str] = None
    location: Optional[FHIRReference] = None
    property: list[dict[str, Any]] = []


class FHIRProcedure(BaseModel):
    """FHIR Procedure resource for sterilization cycles."""
    resourceType: str = "Procedure"
    id: Optional[str] = None
    status: str
    category: Optional[FHIRCodeableConcept] = None
    code: FHIRCodeableConcept
    performedPeriod: Optional[FHIRPeriod] = None
    performer: list[dict[str, Any]] = []
    usedReference: list[FHIRReference] = []
    outcome: Optional[FHIRCodeableConcept] = None
    note: list[dict[str, str]] = []


class FHIRBundle(BaseModel):
    resourceType: str = "Bundle"
    type: str = "searchset"
    total: int = 0
    entry: list[dict[str, Any]] = []
