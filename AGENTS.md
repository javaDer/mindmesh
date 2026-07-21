# MindMesh Agent Instructions

These instructions apply to the entire repository. More specific `AGENTS.md` files may add constraints for their subtree but cannot weaken the security or verification rules here.

## Mission and boundaries

MindMesh is the multi-tenant platform and policy boundary. PowerMem is a memory and experience engine behind `MemoryProvider`; it does not own tenant lifecycle, authentication, RBAC, API keys, or the platform control plane.

Do not add Kubernetes, a second vector database, complex microservice communication, or a complete authentication system without an approved architecture decision.

## Loop Engineering

Every task follows:

1. **Observe** — inspect the task capsule, relevant code, tests, history, and current repository state.
2. **Plan** — state scope, acceptance criteria, risks, and exact verification before editing.
3. **Execute** — make the smallest coherent change; preserve provider boundaries and tenant isolation.
4. **Verify** — run focused tests first, then `make verify`; never delete tests or weaken rules to obtain green output.
5. **Review** — inspect the diff for correctness, security, migrations, API compatibility, and unnecessary scope.
6. **Record** — update the task capsule with commands, results, decisions, API changes, and remaining risks.
7. **Decide** — finish, iterate with a new hypothesis, or stop at a human checkpoint.

Automated loops may make at most three failed attempts against the same goal. After the third failure, stop and report:

- verified facts;
- excluded hypotheses;
- current blocker;
- recommended human checkpoint.

## Definition of done

A task is complete only when:

1. Acceptance criteria are satisfied.
2. Tests are added or updated for changed behavior.
3. `make verify` passes.
4. Database migrations are reversible when migrations are present.
5. API changes are recorded.
6. Tenant isolation has been explicitly reviewed.
7. The task file contains a completion report.

## Security invariants

- Treat client-submitted `tenant_id`, `user_id`, and `agent_id` as untrusted input.
- Derive identity from validated API Key, OAuth, Service Account, or MCP authentication.
- External Agents must use MindMesh Gateway and must never bypass it to reach PowerMem.
- Every tenant-owned database record, cache key, queue message, audit event, and object reference must carry `tenant_id`.
- Apply platform authorization again after Recall and before returning any Context Pack.
- RustFS/S3 object keys must begin with an immutable tenant boundary such as `tenants/<tenant_id>/...`.
- Never auto-publish a Skill without explicit human approval and an auditable review.
- Never reduce test coverage, assertions, lint rules, type checks, or isolation guarantees merely to make CI pass.
- Never commit real credentials. Use `.env.example` only for documented development values.

## Engineering baseline

- Python 3.12+, typed public code, short public docstrings, FastAPI, Pydantic Settings, SQLAlchemy 2, Alembic, pytest, Ruff, mypy, and uv.
- Node.js 22+, pnpm, Next.js, and TypeScript for the future Console.
- PostgreSQL is the control-plane source of truth; Redis is ephemeral coordination and working state; RustFS/S3 stores immutable or large artifacts.
- Provider interfaces may accept an authenticated tenant context but must not expose login, tenant creation, RBAC management, or API-key management.
