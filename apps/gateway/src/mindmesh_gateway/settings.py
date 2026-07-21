from functools import lru_cache

from pydantic import AnyHttpUrl, Field, PostgresDsn, RedisDsn, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Gateway configuration loaded from the documented environment contract."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=True,
    )

    environment: str = Field(default="development", validation_alias="MINDMESH_ENV")
    database_url: PostgresDsn = Field(validation_alias="DATABASE_URL")
    redis_url: RedisDsn = Field(validation_alias="REDIS_URL")
    s3_endpoint: AnyHttpUrl = Field(validation_alias="S3_ENDPOINT")
    s3_access_key: SecretStr = Field(validation_alias="S3_ACCESS_KEY")
    s3_secret_key: SecretStr = Field(validation_alias="S3_SECRET_KEY")
    s3_bucket: str = Field(min_length=1, validation_alias="S3_BUCKET")
    powermem_base_url: AnyHttpUrl = Field(validation_alias="POWERMEM_BASE_URL")


@lru_cache
def get_settings() -> Settings:
    """Load and cache validated Gateway settings."""
    return Settings()
