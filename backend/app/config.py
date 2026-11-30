from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "TaskBoard API"
    database_url: str = "postgresql+psycopg://taskboard:taskboard@localhost:5432/taskboard"
    clerk_issuer: str
    clerk_jwks_url: str
    clerk_authorized_parties: str = ""
    cors_origins: str = "http://localhost:3000"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def allowed_origins(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]

    @property
    def allowed_parties(self) -> list[str]:
        return [party.strip() for party in self.clerk_authorized_parties.split(",") if party.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
