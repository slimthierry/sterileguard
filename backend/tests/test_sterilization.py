import pytest
from datetime import datetime, timezone
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.department_models import Department
from app.models.instrument_models import Autoclave, Instrument
from app.models.user_models import User


class TestSterilization:
    @pytest.fixture
    async def setup_data(self, db_session: AsyncSession):
        dept = Department(name="Chirurgie", code="CHIR", type="surgery", bed_count=30)
        db_session.add(dept)
        await db_session.flush()

        autoclave = Autoclave(
            name="Autoclave A1",
            model="Getinge GSS67H",
            serial_number="AC-001",
            location="Sterilisation Centrale",
            department_id=dept.id,
            status="operational",
        )
        db_session.add(autoclave)
        await db_session.flush()

        instruments = []
        for i in range(3):
            instr = Instrument(
                code=f"INSTR-{i+1:04d}",
                name=f"Pince chirurgicale {i+1}",
                type="surgical",
                category="Pinces",
                department_id=dept.id,
                status="available",
            )
            db_session.add(instr)
            instruments.append(instr)

        await db_session.flush()
        for instr in instruments:
            await db_session.refresh(instr)

        return {
            "department": dept,
            "autoclave": autoclave,
            "instruments": instruments,
        }

    @pytest.mark.asyncio
    async def test_create_cycle(
        self, client: AsyncClient, tech_token: str, setup_data: dict
    ):
        data = setup_data
        response = await client.post(
            "/api/v1/sterilization/cycles",
            json={
                "batch_number": "BATCH-2025-001",
                "autoclave_id": data["autoclave"].id,
                "cycle_type": "steam",
                "temperature_celsius": 134.0,
                "pressure_bar": 2.1,
                "duration_minutes": 18,
                "instrument_ids": [i.id for i in data["instruments"]],
                "started_at": datetime.now(timezone.utc).isoformat(),
            },
            headers={"Authorization": f"Bearer {tech_token}"},
        )
        assert response.status_code == 201
        result = response.json()
        assert result["batch_number"] == "BATCH-2025-001"
        assert result["status"] == "in_progress"
        assert len(result["instrument_ids"]) == 3

    @pytest.mark.asyncio
    async def test_list_cycles(
        self, client: AsyncClient, tech_token: str
    ):
        response = await client.get(
            "/api/v1/sterilization/cycles",
            headers={"Authorization": f"Bearer {tech_token}"},
        )
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data

    @pytest.mark.asyncio
    async def test_list_instruments(
        self, client: AsyncClient, tech_token: str, setup_data: dict
    ):
        response = await client.get(
            "/api/v1/instruments",
            headers={"Authorization": f"Bearer {tech_token}"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["total"] >= 3

    @pytest.mark.asyncio
    async def test_create_instrument(
        self, client: AsyncClient, tech_token: str, setup_data: dict
    ):
        response = await client.post(
            "/api/v1/instruments",
            json={
                "code": "INSTR-NEW-001",
                "name": "Nouveau ciseau chirurgical",
                "type": "surgical",
                "category": "Ciseaux",
                "department_id": setup_data["department"].id,
                "max_sterilization_cycles": 300,
            },
            headers={"Authorization": f"Bearer {tech_token}"},
        )
        assert response.status_code == 201
        data = response.json()
        assert data["code"] == "INSTR-NEW-001"
        assert data["status"] == "available"
