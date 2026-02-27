import pytest
from httpx import AsyncClient

from app.models.user_models import User


class TestDashboard:
    @pytest.mark.asyncio
    async def test_get_dashboard(self, client: AsyncClient, admin_token: str):
        response = await client.get(
            "/api/v1/dashboard",
            headers={"Authorization": f"Bearer {admin_token}"},
        )
        assert response.status_code == 200
        data = response.json()
        assert "infection_rate_gauges" in data
        assert "sterilization_compliance" in data
        assert "expiring_instruments" in data
        assert "pending_cycles" in data
        assert "alerts" in data
        assert "total_instruments" in data
        assert "total_departments" in data
        assert "total_infections_this_month" in data

    @pytest.mark.asyncio
    async def test_dashboard_unauthorized(self, client: AsyncClient):
        response = await client.get("/api/v1/dashboard")
        assert response.status_code == 403

    @pytest.mark.asyncio
    async def test_health_check(self, client: AsyncClient):
        response = await client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["service"] == "SterileGuard"

    @pytest.mark.asyncio
    async def test_surveillance_dashboard(
        self, client: AsyncClient, admin_token: str
    ):
        response = await client.get(
            "/api/v1/surveillance/dashboard",
            headers={"Authorization": f"Bearer {admin_token}"},
        )
        assert response.status_code == 200
        data = response.json()
        assert "rates_by_department" in data
        assert "rates_by_type" in data
        assert "total_infections" in data

    @pytest.mark.asyncio
    async def test_audit_logs(self, client: AsyncClient, admin_token: str):
        response = await client.get(
            "/api/v1/audit/logs",
            headers={"Authorization": f"Bearer {admin_token}"},
        )
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data
