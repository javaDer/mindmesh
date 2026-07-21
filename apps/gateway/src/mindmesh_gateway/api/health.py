from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    """Public health response for the Gateway process."""

    status: Literal["ok"]
    service: Literal["mindmesh-gateway"]


@router.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    """Report process health without requiring downstream infrastructure."""
    return HealthResponse(status="ok", service="mindmesh-gateway")
