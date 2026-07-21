import pytest


@pytest.mark.skip(reason="Integration infrastructure contracts are not implemented in v0.1")
def test_integration_suite_scaffold_is_explicit() -> None:
    """Reserve a visible integration test entry point without claiming coverage."""
