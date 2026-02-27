from datetime import datetime
from typing import Optional

from sqlalchemy import Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, TimestampMixin


class SterilizationCycle(Base, TimestampMixin):
    __tablename__ = "sterilization_cycles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    batch_number: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    autoclave_id: Mapped[int] = mapped_column(Integer, ForeignKey("autoclaves.id"), nullable=False)
    cycle_type: Mapped[str] = mapped_column(String(50), nullable=False)
    temperature_celsius: Mapped[float] = mapped_column(Float, nullable=False)
    pressure_bar: Mapped[float] = mapped_column(Float, nullable=False)
    duration_minutes: Mapped[int] = mapped_column(Integer, nullable=False)
    operator_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    biological_indicator_result: Mapped[str] = mapped_column(
        String(20), default="pending", nullable=False
    )
    chemical_indicator_result: Mapped[str] = mapped_column(
        String(20), default="pending", nullable=False
    )
    status: Mapped[str] = mapped_column(String(50), default="in_progress", nullable=False)
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    completed_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    validated_by: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("users.id"), nullable=True
    )
    validated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )

    def __repr__(self) -> str:
        return f"<SterilizationCycle(id={self.id}, batch='{self.batch_number}', status='{self.status}')>"


class SterilizationCycleInstrument(Base):
    __tablename__ = "sterilization_cycle_instruments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    cycle_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("sterilization_cycles.id"), nullable=False
    )
    instrument_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("instruments.id"), nullable=False
    )
