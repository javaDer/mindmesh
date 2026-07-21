# ADR-002: PostgreSQL is the control-plane source of truth

- Status: Accepted
- Date: 2026-07-21

## Context

Tenant, identity, membership, policy, audit, and durable job state need transactional constraints and an authoritative lifecycle independent of memory-engine internals.

## Decision

Use PostgreSQL 17 as the source of truth for the MindMesh control plane. Redis remains ephemeral coordination and cache infrastructure. PowerMem does not own control-plane entities.

## Consequences

- Future schema changes use reversible Alembic migrations.
- Tenant constraints are enforced close to persisted data and repeated in application authorization.
- Redis loss cannot redefine authoritative membership, policy, or audit state.
