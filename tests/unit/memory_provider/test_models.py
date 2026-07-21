from uuid import UUID, uuid4

from mindmesh_memory_provider import (
    ContextPack,
    MemoryBank,
    MemoryCandidate,
    MemoryProvider,
    MemoryStatus,
    RecallRequest,
    RecallResult,
    RetainRequest,
    RetainResult,
)


def test_recall_models_keep_tenant_scope_and_context_pack_fields() -> None:
    tenant_id = uuid4()
    request = RecallRequest(
        tenant_id=tenant_id,
        query="How should this project verify database changes?",
        banks=[MemoryBank.PROJECT_SHARED],
        limit=5,
        token_budget=1200,
    )
    candidate = MemoryCandidate(
        memory_id=uuid4(),
        tenant_id=tenant_id,
        bank=MemoryBank.PROJECT_SHARED,
        status=MemoryStatus.ACTIVE,
        content="Migrations must include a downgrade path.",
        score=0.91,
        evidence_refs=["s3://mindmesh/tenants/example/evidence/1"],
    )
    result = RecallResult(
        candidates=[candidate],
        context_pack=ContextPack(
            stable_facts=[candidate.content],
            project_constraints=["Database migrations must be reversible."],
            evidence_refs=candidate.evidence_refs,
            token_estimate=18,
        ),
    )

    assert request.tenant_id == tenant_id
    assert request.banks == [MemoryBank.PROJECT_SHARED]
    assert result.candidates[0].tenant_id == tenant_id
    assert result.context_pack.project_constraints
    assert result.context_pack.preferences == []
    assert result.context_pack.recommended_procedures == []
    assert result.context_pack.similar_episodes == []
    assert result.context_pack.known_failures == []
    assert result.context_pack.warnings == []
    assert result.context_pack.conflicts == []


def test_retain_models_expose_memory_outcomes_without_control_plane_operations() -> None:
    tenant_id = uuid4()
    request = RetainRequest(
        tenant_id=tenant_id,
        bank=MemoryBank.USER_PRIVATE,
        content="Prefer concise implementation reports.",
        evidence_refs=["s3://mindmesh/tenants/example/conversations/1"],
    )
    result = RetainResult(memory_id=uuid4(), status=MemoryStatus.CANDIDATE)

    assert request.tenant_id == tenant_id
    assert request.bank is MemoryBank.USER_PRIVATE
    assert isinstance(result.memory_id, UUID)
    assert result.status is MemoryStatus.CANDIDATE
    assert not hasattr(MemoryProvider, "login")
    assert not hasattr(MemoryProvider, "create_tenant")
    assert not hasattr(MemoryProvider, "manage_rbac")
    assert not hasattr(MemoryProvider, "manage_api_key")
