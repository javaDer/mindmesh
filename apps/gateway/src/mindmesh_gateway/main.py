from fastapi import FastAPI

from mindmesh_gateway.api.health import router as health_router


def create_app() -> FastAPI:
    """Create the MindMesh Gateway ASGI application."""
    application = FastAPI(
        title="MindMesh Gateway",
        version="0.1.0",
        description="Governed multi-tenant access to memory and experience services.",
    )
    application.include_router(health_router)
    return application


app = create_app()
