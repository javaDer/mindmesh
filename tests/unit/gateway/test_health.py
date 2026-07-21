import httpx
import pytest

from mindmesh_gateway.main import app


@pytest.mark.asyncio
async def test_health_reports_gateway_status() -> None:
    transport = httpx.ASGITransport(app=app)

    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "mindmesh-gateway",
    }
