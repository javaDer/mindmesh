# Gateway Agent Instructions

The Gateway is the only supported platform entry point for external Agents.

- Derive tenant and actor identity from authenticated credentials; never trust identity IDs supplied by a client.
- Keep authentication, RBAC, audit, policy, and context-budget logic outside PowerMem providers.
- Apply authorization before provider calls and again to Recall results before returning context.
- Keep routes thin, settings explicit, public Python interfaces typed and documented, and behavior covered by tests.
