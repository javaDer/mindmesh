---
name: mindmesh-review
description: Review a MindMesh change for correctness, provider separation, tenant isolation, verification evidence, and task completion.
---

# MindMesh Review

Review the diff and task capsule, prioritizing:

1. Client-controlled identity, missing `tenant_id`, cross-tenant object paths, or direct PowerMem access.
2. Missing post-Recall authorization, unsafe Skill publication, secret exposure, or control-plane logic inside providers.
3. Behavior without tests, migrations without downgrade paths, unrecorded API changes, and verification claims without command output.
4. Scope expansion, duplicated infrastructure, unsupported deployment claims, and misleading runnable placeholders.

Report findings by severity with file references. If no findings remain, state residual risks and the verification commands reviewed.
