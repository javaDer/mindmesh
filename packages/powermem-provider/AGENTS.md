# PowerMem Provider Agent Instructions

- Implement only the `MemoryProvider` contract; do not leak PowerMem-specific types into Gateway or domain packages.
- Do not add tenant lifecycle, login, RBAC, or API-key management to this package.
- Accept identity only from the authenticated Gateway context and preserve `tenant_id` on every operation.
- Never allow external Agents to call PowerMem through this package without Gateway policy checks.
- Add contract tests before adding a real PowerMem transport.
