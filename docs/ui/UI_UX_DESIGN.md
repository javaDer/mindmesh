# MindMesh Web Console UI/UX Design

## Design goals

The Console should make memory provenance, sharing scope, authorization, and lifecycle visible. Operators must be able to distinguish what exists from what an Agent was allowed to receive. Destructive and publication actions require explicit confirmation and an audit reason.

## Information architecture

- **Overview** — health, ingestion volume, Recall latency, token use, policy denials, and open reviews.
- **Memories** — browse by Memory Bank, level, status, tenant-safe subject, source, and time; inspect evidence and supersession chains.
- **Retrieval Lab** — submit an authorized test query, compare candidates with the final Context Pack, and explain exclusions or conflicts.
- **Experiences and Skills** — review learned procedures, known failures, evidence, versions, approvals, publication state, and revocation.
- **Projects and Agents** — view scoped configuration and memberships after the control plane exists.
- **Audit** — filter security, retrieval, retention, policy, credential, and publication events.

## Core interaction principles

1. Always show organization/project context and Memory Bank near memory content.
2. Label raw provider candidates separately from policy-approved output.
3. Make evidence references and lifecycle state one click away.
4. Require a reason and confirmation for invalidation, deletion, export, and Skill publication.
5. Use permission-aware empty and error states; never imply missing data when access was denied.
6. Preserve keyboard navigation, semantic headings, visible focus, adequate contrast, and non-color status cues.

## Key future flows

### Memory review

Select a bank and status, inspect an Atom or Scenario, compare evidence, then activate, supersede, invalidate, archive, or request correction according to policy.

### Retrieval diagnosis

Enter a query and context budget, inspect PowerMem candidates, see post-Recall authorization decisions, then review the final Context Pack fields and token estimate.

### Skill approval

Review procedure, known failures, evidence coverage, affected tenants, version diff, and risk checks. A human explicitly approves or rejects; the system never publishes automatically.

## v0.1 implementation status

No UI is implemented. `apps/console/package.json` only reserves workspace metadata and must not be presented as a runnable Next.js application.
