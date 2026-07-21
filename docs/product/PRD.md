# MindMesh Product Requirements Document

## Product intent

MindMesh gives organizations a governed memory and experience layer that multiple software Agents can use without sharing raw credentials or bypassing tenant policy. It combines a platform control plane with PowerMem's specialized memory engine.

## Problem

Agent memory is commonly fragmented by client, session, and vendor. Raw histories are difficult to govern, retrieval lacks consistent permission checks, learned procedures are hard to review, and platform identity concerns become tangled with memory-engine internals.

## Users

- Platform administrators managing organizations, policies, credentials, and audit.
- Team and project owners curating shared knowledge and procedures.
- Individual users controlling private preferences and memory.
- Agent developers integrating Codex, Claude Code, OpenClaw, and future clients.
- Security reviewers investigating access and Skill publication decisions.

## v0.1 scope

- Repository and engineering conventions.
- Minimal Gateway health endpoint and typed environment settings.
- Provider-neutral Recall and Retain contracts.
- Architecture, UI/UX, ADR, task, CI, and local infrastructure baselines.
- Explicit boundaries for tenant identity, PowerMem, object storage, and Skill approval.

## Out of scope for v0.1

- Tenant and identity database models.
- Authentication, RBAC enforcement, MCP protocol implementation, and audit persistence.
- A real PowerMem client or bundled PowerMem service.
- A runnable Web Console, CLI, worker, or Agent adapter.
- Production deployment and high availability.

## Product capabilities roadmap

1. **Control plane** — organizations, tenants, users, agents, projects, memberships, service accounts, and credentials.
2. **Governed memory** — capture evidence, retain memories by bank, recall candidates, reauthorize, and assemble budgeted Context Packs.
3. **Experience and Skills** — learn procedures and failures, review provenance, approve, package, publish, revoke, and export Skills.
4. **Operations** — audit, policy simulation, quotas, lifecycle management, observability, and data export/deletion.
5. **Integrations** — CLI and adapters with consistent identity and context semantics.

## Success measures

- Zero known cross-tenant retrieval or object-path violations.
- Every Context Pack can point to evidence and an authorization decision.
- Retrieval quality and token-budget utilization are measurable by project and Agent.
- Skill publication has a human approval record and reversible lifecycle.
- New Agent adapters integrate through stable Gateway and provider-neutral contracts.

## Open product questions

- Default retention and decay policy by Memory Bank.
- Required evidence threshold for promoting candidates to active memory or Skills.
- Organization policy precedence over team, project, user, and Agent preferences.
- PowerMem deployment and contract versioning after official integration details are validated.
