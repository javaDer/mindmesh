# ADR-001: Use PowerMem as the memory and experience engine

- Status: Accepted for v0.1 architecture
- Date: 2026-07-21

## Context

MindMesh needs extraction, consolidation, decay, hybrid retrieval, and experience learning without rebuilding those capabilities in its platform control plane.

## Decision

Use PowerMem behind the provider-neutral `MemoryProvider` boundary. PowerMem owns memory-engine behavior, while MindMesh owns identity, tenants, authorization, audit, policy, and context delivery.

## Consequences

- Gateway and domain code do not depend on PowerMem-specific types.
- A real adapter and deployment are deferred until official API and deployment details are confirmed.
- Provider results require platform authorization before use.
- MindMesh does not introduce a second vector database in v0.1.
