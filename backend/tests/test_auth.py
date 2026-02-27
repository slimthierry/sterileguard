import pytest
from httpx import AsyncClient

from app.models.user_models import User


class TestAuth:
    @pytest.mark.asyncio
    async def test_login_success(self, client: AsyncClient, admin_user: User):
        response = await client.post(
            "/api/v1/auth/login",
            json={"email": "admin@sterileguard.test", "password": "admin123"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["token_type"] == "bearer"
        assert data["email"] == "admin@sterileguard.test"
        assert data["role"] == "admin"
        assert "access_token" in data

    @pytest.mark.asyncio
    async def test_login_invalid_password(self, client: AsyncClient, admin_user: User):
        response = await client.post(
            "/api/v1/auth/login",
            json={"email": "admin@sterileguard.test", "password": "wrong"},
        )
        assert response.status_code == 401

    @pytest.mark.asyncio
    async def test_login_nonexistent_user(self, client: AsyncClient):
        response = await client.post(
            "/api/v1/auth/login",
            json={"email": "nobody@sterileguard.test", "password": "test"},
        )
        assert response.status_code == 401

    @pytest.mark.asyncio
    async def test_get_me(self, client: AsyncClient, admin_token: str):
        response = await client.get(
            "/api/v1/auth/me",
            headers={"Authorization": f"Bearer {admin_token}"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == "admin@sterileguard.test"
        assert data["role"] == "admin"

    @pytest.mark.asyncio
    async def test_get_me_unauthorized(self, client: AsyncClient):
        response = await client.get("/api/v1/auth/me")
        assert response.status_code == 403

    @pytest.mark.asyncio
    async def test_register_user(self, client: AsyncClient, admin_token: str):
        response = await client.post(
            "/api/v1/auth/register",
            json={
                "email": "new@sterileguard.test",
                "name": "New User",
                "password": "newuser123",
                "role": "infirmier_hygieniste",
                "service": "Hygiene",
            },
            headers={"Authorization": f"Bearer {admin_token}"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == "new@sterileguard.test"
        assert data["role"] == "infirmier_hygieniste"

    @pytest.mark.asyncio
    async def test_register_duplicate_email(self, client: AsyncClient, admin_token: str, admin_user: User):
        response = await client.post(
            "/api/v1/auth/register",
            json={
                "email": "admin@sterileguard.test",
                "name": "Duplicate",
                "password": "test123",
                "role": "admin",
            },
            headers={"Authorization": f"Bearer {admin_token}"},
        )
        assert response.status_code == 409
