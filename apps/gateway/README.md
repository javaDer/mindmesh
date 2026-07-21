# MindMesh Gateway

The Gateway will provide authenticated HTTP and MCP access to MindMesh. In v0.1 it exposes only `GET /health`; authentication, RBAC, audit persistence, and business routes are deliberately not implemented.

Run it from the repository root:

```bash
cp .env.example .env
uv sync
make gateway
```

The environment contract is defined in `mindmesh_gateway.settings.Settings`. Missing infrastructure credentials fail when settings are loaded, while the health endpoint remains independent of downstream services.
