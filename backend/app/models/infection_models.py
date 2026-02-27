from datetime import datetime
from typing import Optional

from sqlalchemy import Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, TimestampMixin


class InfectionCase(Base, TimestampMixin):
    __tablename__ = "infection_cases"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    patient_ipp: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    patient_name: Mapped[str] = mapped_column(String(255), nullable=False)
    department_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("departments.id"), nullable=False
    )
    infection_type: Mapped[str] = mapped_column(String(50), nullable=False)
    organism: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    icd10_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    detection_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    source: Mapped[str] = mapped_column(String(20), nullable=False, default="nosocomial")
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="suspected")
    linked_instrument_id: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("instruments.id"), nullable=True
    )
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    reported_by: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id"), nullable=False
    )

    def __repr__(self) -> str:
        return f"<InfectionCase(id={self.id}, patient_ipp='{self.patient_ipp}', type='{self.infection_type}')>"
