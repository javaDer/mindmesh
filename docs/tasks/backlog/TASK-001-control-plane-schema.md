# TASK-001: Control-plane schema

## Goal

Define and migrate the initial PostgreSQL models for Tenant, User, Agent, Project, Membership, and Service Account.

## Context

PostgreSQL 17 is MindMesh's control-plane source of truth. PowerMem must not own these models. The schema will later support authentication-derived identity, tenant isolation, RBAC, audit, and provider calls.

## In scope

- SQLAlchemy 2 models and typed identifiers.
- Explicit `tenant_id` on every tenant-owned model.
- Membership constraints and Service Account ownership.
- Alembic upgrade and downgrade migrations.
- Unit and PostgreSQL integration tests for constraints and isolation-oriented queries.
- A concise schema and API-impact record.

## Out of scope

- Login flows, OAuth providers, API-key issuance, RBAC policy evaluation, UI, PowerMem integration, or seed production data.

## Acceptance criteria

- Tenant, User, Agent, Project, Membership, and Service Account models exist with documented ownership and uniqueness constraints.
- Tenant-owned queries require a tenant boundary and cannot accidentally return another tenant's rows.
- Membership relationships cannot reference incompatible tenants.
- Service Account secrets are never stored in plaintext.
- Upgrade creates the schema and downgrade cleanly removes only this task's objects.
- Tests demonstrate constraints, rollback, and cross-tenant denial behavior.

## Verification

```bash
uv run alembic upgrade head
uv run pytest tests/unit -k control_plane
uv run pytest tests/integration -k control_plane
uv run alembic downgrade -1
make verify
```

## Required output

- Models, migration, tests, and schema documentation.
- Completion report with commands and results.
- API change note and tenant-isolation review.

## Stop conditions

- Stop if identity or ownership semantics require a product decision not captured in an ADR.
- Stop if a migration cannot be made reversible without data loss.
- Stop after three failed repair attempts and report verified facts, excluded hypotheses, the blocker, and a recommended human checkpoint.
