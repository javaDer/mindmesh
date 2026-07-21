from uuid import uuid4

from mindmesh_memory_provider import (
    ContextPack,
    MemoryProvider,
    MemoryStatus,
    RecallRequest,
    RecallResult,
    RetainRequest,
    RetainResult,
)


class InMemoryProvider:
    async def recall(self, request: RecallRequest) -> RecallResult:
        return RecallResult(candidates=[], context_pack=ContextPack())

    async def retain(self, request: RetainRequest) -> RetainResult:
        return RetainResult(memory_id=uuid4(), status=MemoryStatus.CANDIDATE)


def test_memory_provider_is_a_runtime_checkable_structural_contract() -> None:
    assert isinstance(InMemoryProvider(), MemoryProvider)
