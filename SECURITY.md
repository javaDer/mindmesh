# Security Policy

## Reporting a vulnerability

Do not open a public issue for a suspected vulnerability. Use GitHub's private vulnerability reporting for this repository. If that channel is unavailable, contact the repository maintainers privately and include impact, affected revision, and reproducible steps without real tenant data.

## Security baseline

- The Gateway derives tenant and actor identity from validated credentials; request bodies and headers cannot assert trusted identity directly.
- External Agents never receive direct PowerMem, PostgreSQL, Redis, or object-store credentials.
- Tenant-owned database rows, cache keys, queue messages, and S3-compatible object keys include an enforced tenant boundary.
- Recall output is treated as untrusted candidate context until post-retrieval authorization and policy checks complete.
- Skill publication requires human review.
- `.env.example` contains development placeholders only. Production secrets belong in a dedicated secret manager.

The v0.1 starter does not yet implement authentication or production hardening and must not be exposed as a production service.
