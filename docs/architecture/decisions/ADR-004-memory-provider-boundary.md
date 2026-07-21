# ADR-004: Decouple platform code with MemoryProvider

- Status: Accepted
- Date: 2026-07-21

## Context

Coupling Gateway APIs to PowerMem transport or models would mix platform control-plane concerns with memory-engine implementation and make contract testing difficult.

## Decision

Define provider-neutral Recall and Retain request/result models plus an asynchronous `MemoryProvider` protocol. The contract carries authenticated tenant context needed for memory operations but excludes login, tenant creation, RBAC management, and API-key management.

## Consequences

- PowerMem becomes an adapter package rather than a platform dependency.
- Alternate test providers can validate Gateway policy without introducing another production memory database.
- Provider results remain candidates and never bypass post-Recall authorization.
