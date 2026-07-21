# Contributing to MindMesh

MindMesh is in an early architecture phase. Start from an issue or task capsule with explicit acceptance criteria, then keep changes narrow enough to review tenant isolation and provider boundaries.

## Development workflow

1. Create a focused branch from `main`.
2. Update or add a task capsule under `docs/tasks/`.
3. Write a failing test before implementing changed Python behavior.
4. Use typed public interfaces and short docstrings.
5. Run `make verify` and record the result in the task capsule.
6. Open a pull request using the repository template.

Do not commit secrets, production data, generated object-store artifacts, or local environment files. Architecture changes should include an ADR. Database changes must use reversible Alembic migrations.

The Console is only a scaffold in v0.1; do not claim frontend commands work until Next.js and its tests are intentionally installed.
