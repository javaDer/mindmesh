# ADR-003: Store large and raw artifacts through the S3 protocol

- Status: Accepted
- Date: 2026-07-21

## Context

Raw conversations, evidence, tool output, traces, Skill packages, and exports can be large, immutable, or unsuitable for relational rows.

## Decision

Use RustFS through the S3 protocol in production-oriented designs. Local development may use an explicitly labeled compatible S3 placeholder. Every object key begins with an immutable tenant prefix.

## Consequences

- Object metadata and authorization references remain in PostgreSQL.
- Presigned URLs are short-lived and permission-scoped.
- Cross-tenant copies and exports require explicit platform authorization and audit.
