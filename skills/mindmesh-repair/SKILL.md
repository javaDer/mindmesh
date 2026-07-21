---
name: mindmesh-repair
description: Diagnose and repair a MindMesh failure without weakening tests, types, policy, or tenant isolation.
---

# MindMesh Repair

1. Reproduce the failure with the narrowest deterministic command.
2. Record verified facts and form one falsifiable root-cause hypothesis.
3. Add or refine a failing regression test before changing behavior.
4. Apply one targeted repair and rerun the focused test, then `make verify`.
5. Never delete tests, suppress relevant diagnostics, bypass the Gateway, or relax tenant checks.
6. Use no more than three failed attempts. On the third failure, stop with verified facts, excluded hypotheses, the blocker, and a human checkpoint.
