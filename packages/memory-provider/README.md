# MemoryProvider boundary

This package defines transport-neutral Pydantic models and a Python `Protocol` for retaining and recalling memory. Platform code depends on this boundary rather than a concrete PowerMem client.

The boundary may carry a tenant identifier already derived and authorized by MindMesh Gateway. It must not implement login, tenant creation, RBAC management, or API-key management. Recall output remains subject to platform authorization before it enters a Context Pack.
