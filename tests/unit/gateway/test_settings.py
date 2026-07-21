import pytest
from pydantic import ValidationError

from mindmesh_gateway.settings import Settings

REQUIRED_VARIABLES = (
    "DATABASE_URL",
    "REDIS_URL",
    "S3_ENDPOINT",
    "S3_ACCESS_KEY",
    "S3_SECRET_KEY",
    "S3_BUCKET",
    "POWERMEM_BASE_URL",
)


def test_settings_fail_clearly_when_infrastructure_configuration_is_missing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    for variable in REQUIRED_VARIABLES:
        monkeypatch.delenv(variable, raising=False)

    with pytest.raises(ValidationError):
        Settings(_env_file=None)


def test_settings_load_the_documented_environment_contract(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    values = {
        "MINDMESH_ENV": "test",
        "DATABASE_URL": "postgresql+psycopg://mindmesh:test@db/mindmesh",
        "REDIS_URL": "redis://cache:6379/0",
        "S3_ENDPOINT": "http://objects:9000",
        "S3_ACCESS_KEY": "test-access",
        "S3_SECRET_KEY": "test-secret",
        "S3_BUCKET": "mindmesh-test",
        "POWERMEM_BASE_URL": "http://powermem:8080",
    }
    for variable, value in values.items():
        monkeypatch.setenv(variable, value)

    settings = Settings(_env_file=None)

    assert settings.environment == "test"
    assert str(settings.database_url) == values["DATABASE_URL"]
    assert str(settings.redis_url) == values["REDIS_URL"]
    assert str(settings.s3_endpoint) == f'{values["S3_ENDPOINT"]}/'
    assert settings.s3_access_key.get_secret_value() == values["S3_ACCESS_KEY"]
    assert settings.s3_secret_key.get_secret_value() == values["S3_SECRET_KEY"]
    assert settings.s3_bucket == values["S3_BUCKET"]
    assert str(settings.powermem_base_url) == f'{values["POWERMEM_BASE_URL"]}/'
