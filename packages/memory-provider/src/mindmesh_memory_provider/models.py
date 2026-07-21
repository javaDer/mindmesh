from enum import StrEnum
from typing import Annotated
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ContractModel(BaseModel):
    """Base model that rejects undeclared provider fields."""

    model_config = ConfigDict(extra="forbid")


class MemoryBank(StrEnum):
    """Authorized sharing scope used for memory retention and Recall."""

    ORGANIZATION_SHARED = "organization_shared"
    TEAM_SHARED = "team_shared"
    USER_PRIVATE = "user_private"
    PROJECT_SHARED = "project_shared"
    AGENT_PRIVATE = "agent_private"
    SESSION_WORKING = "session_working"


class MemoryStatus(StrEnum):
    """Lifecycle state of a retained memory."""

    CAPTURED = "captured"
    CANDIDATE = "candidate"
    ACTIVE = "active"
    SUPERSEDED = "superseded"
    INVALIDATED = "invalidated"
    ARCHIVED = "archived"
    DELETED = "deleted"


class ContextPack(ContractModel):
    """Budgeted context assembled from authorized Recall candidates."""

    stable_facts: list[str] = Field(default_factory=list)
    preferences: list[str] = Field(default_factory=list)
    project_constraints: list[str] = Field(default_factory=list)
    recommended_procedures: list[str] = Field(default_factory=list)
    similar_episodes: list[str] = Field(default_factory=list)
    known_failures: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    conflicts: list[str] = Field(default_factory=list)
    evidence_refs: list[str] = Field(default_factory=list)
    token_estimate: Annotated[int, Field(ge=0)] = 0


class RecallRequest(ContractModel):
    """Provider-neutral request for tenant-scoped memory candidates."""

    tenant_id: UUID
    query: Annotated[str, Field(min_length=1)]
    banks: Annotated[list[MemoryBank], Field(min_length=1)]
    limit: Annotated[int, Field(ge=1, le=100)] = 10
    token_budget: Annotated[int, Field(ge=1)] = 2000
    project_id: UUID | None = None
    user_id: UUID | None = None
    agent_id: UUID | None = None


class MemoryCandidate(ContractModel):
    """Memory candidate returned by a provider before platform reauthorization."""

    memory_id: UUID
    tenant_id: UUID
    bank: MemoryBank
    status: MemoryStatus
    content: Annotated[str, Field(min_length=1)]
    score: Annotated[float, Field(ge=0.0, le=1.0)]
    evidence_refs: list[str] = Field(default_factory=list)


class RecallResult(ContractModel):
    """Provider Recall output and its preliminary Context Pack representation."""

    candidates: list[MemoryCandidate]
    context_pack: ContextPack


MetadataValue = str | int | float | bool | None


class RetainRequest(ContractModel):
    """Provider-neutral request to retain tenant-scoped memory content."""

    tenant_id: UUID
    bank: MemoryBank
    content: Annotated[str, Field(min_length=1)]
    evidence_refs: Annotated[list[str], Field(min_length=1)]
    metadata: dict[str, MetadataValue] = Field(default_factory=dict)
    project_id: UUID | None = None
    user_id: UUID | None = None
    agent_id: UUID | None = None


class RetainResult(ContractModel):
    """Result of accepting content into the provider memory lifecycle."""

    memory_id: UUID
    status: MemoryStatus
