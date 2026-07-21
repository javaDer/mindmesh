# MindMesh System Design

## 1. Purpose and current status

MindMesh is a multi-tenant control plane and governed access layer for memory and experience services. The v0.1 repository defines boundaries and verification entry points; it does not implement the production control plane, authentication, full retrieval pipeline, or PowerMem transport.

## 2. Component boundaries

```mermaid
flowchart TB
    Clients[Console / CLI / Agent adapters] --> Gateway
    Gateway --> Identity[Authentication-derived request context]
    Gateway --> Policy[RBAC / policy / context budget]
    Gateway --> Audit[Audit events]
    Gateway --> DB[(PostgreSQL 17)]
    Gateway --> Cache[(Redis)]
    Gateway --> Objects[(RustFS via S3)]
    Gateway --> Provider[MemoryProvider]
    Provider --> PowerMem[PowerMem engine]
    PowerMem --> Provider
    Provider --> Reauth[Post-Recall authorization]
    Reauth --> Builder[Context Builder]
    Builder --> Gateway
```

### MindMesh Gateway

Owns authentication, tenant isolation, RBAC, MCP exposure, audit, policy, quotas, context budgets, and platform API contracts. It is the only supported entry point for external Agents.

### PowerMem

Owns memory extraction, consolidation, decay, hybrid retrieval, and experience learning. It does not own tenant creation, user login, RBAC, API keys, or other control-plane functions. MindMesh accesses it only through `MemoryProvider`.

### PostgreSQL 17

The source of truth for tenants, identities, projects, memberships, service accounts, policy configuration, memory metadata required by the platform, audit indices, and job state that must survive Redis loss.

### Redis

Provides ephemeral queues, caching, distributed locks, session working memory, and rate limiting. Redis is not the authoritative store for tenant configuration or durable audit records.

### RustFS / S3

Stores raw conversations, evidence, tool output, traces, Skill packages, and exports. Object keys must be tenant scoped:

```text
tenants/<immutable-tenant-id>/<artifact-class>/<object-id>/<version>
```

Presigned access must be short-lived, action-specific, and issued only after authorization.

## 3. Identity and tenant security

The platform does not trust a client's `tenant_id`, `user_id`, or `agent_id`. The Gateway derives an immutable request context from a validated API Key, OAuth token, Service Account credential, or MCP authentication exchange. Client-provided IDs may act only as resource selectors and must match authorized claims.

Every tenant-owned PostgreSQL row, Redis key, queue payload, audit event, provider request, and object-store path carries `tenant_id`. Database access should make tenant scope mandatory rather than optional.

External Agents cannot access PowerMem directly. A Recall request follows two authorization gates:

1. Authorize the requested banks, project, user, Agent, and budget before provider access.
2. Treat provider results as candidates and authorize each result again before Context Pack construction.

This second check protects against stale indexes, provider defects, incorrectly classified memories, and policy changes after ingestion.

## 4. Memory model

Memory is organized by abstraction level:

```text
L0 Evidence
  → L1 Atom
    → L2 Scenario
      → L3 User / Project / Team / Agent Model
        → L4 Skill
```

- **L0 Evidence**: immutable or append-only source material such as conversation fragments, tool outputs, traces, and external artifacts.
- **L1 Atom**: a small extracted fact, preference, constraint, observation, or failure with evidence references.
- **L2 Scenario**: a contextualized episode, workflow, decision, or repeated pattern composed from Atoms.
- **L3 Model**: a maintained model of a User, Project, Team, or Agent, including stable preferences and constraints.
- **L4 Skill**: a reusable procedure or operating pattern with provenance, risks, versioning, and explicit human approval before publication.

### Memory Banks

| Bank | Intended scope |
|---|---|
| `organization_shared` | Organization-governed shared knowledge |
| `team_shared` | Team-scoped facts and procedures |
| `user_private` | Private user preferences and memories |
| `project_shared` | Project facts, constraints, decisions, and experiences |
| `agent_private` | Agent-specific operating memory |
| `session_working` | Short-lived working context for an authenticated session |

Bank selection never replaces authorization. A shared label does not imply access by every actor in a tenant.

### Memory lifecycle states

```text
captured → candidate → active → superseded → archived
                         ↘ invalidated
any retained state       → deleted
```

- `captured`: evidence or extraction has entered the pipeline.
- `candidate`: proposed memory awaiting validation, consolidation, or policy checks.
- `active`: eligible for authorized Recall.
- `superseded`: replaced by a newer memory while preserving provenance.
- `invalidated`: known incorrect or unsafe and excluded from Recall.
- `archived`: retained for history but excluded from normal Recall.
- `deleted`: inaccessible tombstone or completed deletion state according to policy.

## 5. MemoryProvider boundary

Platform applications depend on provider-neutral `RecallRequest`, `RecallResult`, `RetainRequest`, `RetainResult`, and `MemoryProvider`. Requests carry an already authenticated tenant boundary and memory-specific selectors. They do not expose user login, tenant creation, RBAC management, or API-key management.

PowerMem is one implementation of this contract. Provider-specific scoring, transport, and deployment details remain inside `packages/powermem-provider`.

## 6. Recall and Context Pack flow

```mermaid
sequenceDiagram
    participant Agent
    participant Gateway
    participant Policy
    participant Provider as MemoryProvider / PowerMem
    participant Builder as Context Builder
    Agent->>Gateway: Recall request + credential
    Gateway->>Gateway: Derive tenant and actor identity
    Gateway->>Policy: Authorize scope, banks, and budget
    Policy-->>Gateway: Allowed provider request
    Gateway->>Provider: RecallRequest with trusted tenant context
    Provider-->>Gateway: RecallResult candidates
    Gateway->>Policy: Reauthorize each candidate
    Policy-->>Gateway: Allowed candidates + warnings/conflicts
    Gateway->>Builder: Candidates + token budget
    Builder-->>Gateway: Context Pack
    Gateway-->>Agent: Authorized Context Pack + audit reference
```

A Context Pack includes at least:

- `stable_facts`
- `preferences`
- `project_constraints`
- `recommended_procedures`
- `similar_episodes`
- `known_failures`
- `warnings`
- `conflicts`
- `evidence_refs`
- `token_estimate`

Context building must be deterministic enough to audit which candidates were selected, excluded, shortened, or rejected under a token budget.

## 7. Retain flow

The Gateway authenticates the actor, authorizes the target bank, stores or references L0 Evidence in the tenant-scoped object store, records audit metadata, and calls `MemoryProvider.retain`. Provider output is not an authority to change tenant membership, permissions, or publication status.

## 8. Skill governance

Learned L4 Skills keep evidence references, version information, scope, known failures, and review state. No system or Agent may publish a Skill automatically. Publication, cross-tenant sharing, and revocation require explicit human approval and an audit record.

## 9. Failure handling and observability

- Downstream unavailability must fail closed for protected data access.
- Provider timeouts and malformed results must not bypass post-Recall authorization.
- Durable jobs use idempotency keys and store authoritative state in PostgreSQL; Redis loss may delay work but must not invent success.
- Audit records identify tenant, derived actor, action, resource, policy result, correlation ID, and evidence references without logging secrets.

## 10. Deployment baseline

Local development uses PostgreSQL 17, Redis, and an S3-compatible placeholder. PowerMem remains external through `POWERMEM_BASE_URL` until its official deployment contract is confirmed. Kubernetes, high availability, and production secret management are outside v0.1.

## 11. Verification principles

CI installs Python dependencies with uv, then runs Ruff, mypy, and pytest. Future integration tests must verify tenant isolation and reversible migrations against PostgreSQL. Tests and rules must never be weakened solely to make CI pass.
