import pytest
from datetime import datetime, timezone
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.department_models import Department
from app.models.user_models import User


class TestInfections:
    @pytest.fixture
    async def department(self, db_session: AsyncSession) -> Department:
        dept = Department(name="Reanimation", code="REA", type="icu", bed_count=20)
        db_session.add(dept)
        await db_session.flush()
        await db_session.refresh(dept)
        return dept

    @pytest.mark.asyncio
    async def test_create_infection_case(
        self, client: AsyncClient, hygienist_token: str, department: Department
    ):
        response = await client.post(
            "/api/v1/infections",
            json={
                "patient_ipp": "IPP-2025-00001",
                "patient_name": "Jean Dupont",
                "department_id": department.id,
                "infection_type": "bloodstream",
                "organism": "MRSA",
                "icd10_code": "A41.02",
                "detection_date": datetime.now(timezone.utc).isoformat(),
                "source": "nosocomial",
            },
            headers={"Authorization": f"Bearer {hygienist_token}"},
        )
        assert response.status_code == 201
        data = response.json()
        assert data["patient_ipp"] == "IPP-2025-00001"
        assert data["infection_type"] == "bloodstream"
        assert data["organism"] == "MRSA"
        assert data["status"] == "suspected"

    @pytest.mark.asyncio
    async def test_list_infections(
        self, client: AsyncClient, hygienist_token: str
    ):
        response = await client.get(
            "/api/v1/infections",
            headers={"Authorization": f"Bearer {hygienist_token}"},
        )
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data

    @pytest.mark.asyncio
    async def test_update_infection_status(
        self, client: AsyncClient, hygienist_token: str, department: Department
    ):
        create_response = await client.post(
            "/api/v1/infections",
            json={
                "patient_ipp": "IPP-2025-00002",
                "patient_name": "Marie Martin",
                "department_id": department.id,
                "infection_type": "surgical_site",
                "detection_date": datetime.now(timezone.utc).isoformat(),
                "source": "nosocomial",
            },
            headers={"Authorization": f"Bearer {hygienist_token}"},
        )
        case_id = create_response.json()["id"]

        update_response = await client.put(
            f"/api/v1/infections/{case_id}",
            json={
                "status": "confirmed",
                "organism": "E. coli",
                "icd10_code": "T81.4",
            },
            headers={"Authorization": f"Bearer {hygienist_token}"},
        )
        assert update_response.status_code == 200
        data = update_response.json()
        assert data["status"] == "confirmed"
        assert data["organism"] == "E. coli"

    @pytest.mark.asyncio
    async def test_filter_infections_by_department(
        self, client: AsyncClient, hygienist_token: str, department: Department
    ):
        response = await client.get(
            f"/api/v1/infections?department_id={department.id}",
            headers={"Authorization": f"Bearer {hygienist_token}"},
        )
        assert response.status_code == 200

    @pytest.mark.asyncio
    async def test_filter_infections_by_type(
        self, client: AsyncClient, hygienist_token: str
    ):
        response = await client.get(
            "/api/v1/infections?infection_type=bloodstream",
            headers={"Authorization": f"Bearer {hygienist_token}"},
        )
        assert response.status_code == 200
