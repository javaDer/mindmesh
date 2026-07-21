# MindMesh

MindMesh is a multi-tenant memory and experience platform for Codex, Claude Code, OpenClaw, and other software agents. It provides a governed platform boundary around PowerMem: the Gateway owns identity, tenant isolation, authorization, policy, audit, and context budgets, while PowerMem remains responsible for memory extraction, consolidation, decay, hybrid retrieval, and experience learning.

> Status: **v0.1 starter repository**. The repository currently contains architecture contracts, a minimal Gateway health endpoint, provider interfaces, local infrastructure definitions, and verification entry points. It does not yet contain the control-plane schema, production authentication, a working Web Console, or a bundled PowerMem deployment.

## Architecture

```mermaid
flowchart LR
    A[Codex / Claude Code / OpenClaw] --> B[CLI and Agent Adapters]
    C[Web Console] --> G[MindMesh Gateway]
    B --> G
    G -->|authenticated tenant context| P[MemoryProvider]
    P --> PM[PowerMem]
    G --> PG[(PostgreSQL 17)]
    G --> R[(Redis)]
    G --> S[(RustFS / S3)]
    PM -->|memory and experience operations| P
    G -->|authorized Context Pack| A
```

- **MindMesh Gateway**: authentication, tenant isolation, RBAC, MCP, policy, audit, and context budgeting.
- **PowerMem**: memory extraction, consolidation, decay, hybrid retrieval, and experience learning. It is not the platform control plane.
- **PostgreSQL 17**: source of truth for platform metadata and control-plane records.
- **Redis**: queues, cache, locks, working memory, and rate limiting.
- **RustFS / S3**: raw conversations, evidence, tool outputs, traces, Skill packages, and exports.
- **Web Console, CLI, and adapters**: operator and Agent access through the Gateway only.

## Quick start

Prerequisites:

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)
- Docker with Compose (only for local infrastructure)
- Node.js 22+ and pnpm (reserved for the Console scaffold)

```bash
cp .env.example .env
uv sync
make verify
make dev-up
make gateway
```

The local Compose passwords are development-only. Configure `POWERMEM_BASE_URL` to an independently deployed PowerMem endpoint; this repository intentionally does not guess an image or deployment procedure.

## Repository structure

```text
apps/          Gateway, worker, Console, and CLI entry points
packages/      Domain and provider boundaries shared by applications
integrations/  Agent-specific adapters
skills/        Project-local Agent workflow Skills
docs/          Product, architecture, UI/UX, decisions, and task capsules
tests/         Unit, integration, contract, and acceptance tests
```

## Loop Engineering

Work follows a bounded feedback loop:

```text
Observe → Plan → Execute → Verify → Review → Record → Decide
```

Every task must define acceptance criteria and verification. Automated repair stops after three failed attempts and reports verified facts, excluded hypotheses, the current blocker, and a recommended human checkpoint. See [AGENTS.md](AGENTS.md) for the completion contract.

## Security boundaries

- Never trust client-supplied `tenant_id`, `user_id`, or `agent_id`; derive identity from API Key, OAuth, Service Account, or MCP authentication.
- External Agents cannot access PowerMem directly.
- Every tenant-owned record and object path carries a tenant boundary.
- Recall results receive a second platform authorization check before context is returned.
- Skills are never published automatically without human approval.
- Tests and isolation rules must not be weakened to make CI pass.

See [System Design](docs/architecture/SYSTEM_DESIGN.md) and [Security Policy](SECURITY.md) for the full baseline.

## Roadmap

1. Control-plane schema for Tenant, User, Agent, Project, Membership, and Service Account.
2. Authentication-derived request context, RBAC, and audit trail.
3. PowerMem provider adapter and contract tests.
4. Context Pack construction and policy enforcement.
5. Agent adapters, CLI workflows, and an operational Web Console.
6. Skill review, packaging, and governed publication.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), and [SECURITY.md](SECURITY.md) before opening a change.

## License

MindMesh is available under the [MIT License](LICENSE).
