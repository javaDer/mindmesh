---
name: mindmesh-feature
description: Implement a scoped MindMesh feature using its task capsule, tenant boundary, provider contracts, and verification loop.
---

# MindMesh Feature

1. Read root and subtree `AGENTS.md` files and the active task capsule.
2. Confirm acceptance criteria, excluded scope, identity derivation, tenant isolation, and API/provider boundaries.
3. Add a failing test for each behavior before implementation.
4. Make the smallest typed change; keep PowerMem behind `MemoryProvider`.
5. Run focused tests and `make verify`.
6. Review migrations for rollback, record API changes, and add a completion report to the task capsule.
7. Stop after three failed repair attempts and report the required human checkpoint fields.
