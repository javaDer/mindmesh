from typing import Protocol, runtime_checkable

from mindmesh_memory_provider.models import (
    RecallRequest,
    RecallResult,
    RetainRequest,
    RetainResult,
)


@runtime_checkable
class MemoryProvider(Protocol):
    """Asynchronous memory-engine contract used by the MindMesh platform."""

    async def recall(self, request: RecallRequest) -> RecallResult:
        """Return tenant-scoped candidates for later platform authorization."""
        ...

    async def retain(self, request: RetainRequest) -> RetainResult:
        """Accept authorized content into the memory lifecycle."""
        ...
