"""
Application settings, loaded from environment variables (via api/.env locally,
or platform env vars in production on Railway/Render).

Every setting used anywhere in the app should be declared here — this is the
single place that knows what configuration the app needs, so a missing env
var fails loudly at startup instead of surfacing as a confusing bug later.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    environment: str = "development"

    # Supabase Postgres connection string. Empty by default so the app can
    # still boot locally before you've configured a real database (useful
    # for just checking the server runs during Milestone 0).
    database_url: str = ""

    # Supabase project settings, used for JWT verification (Milestone 1)
    # and Storage access (Milestone 4).
    supabase_url: str = ""
    supabase_jwt_secret: str = ""
    supabase_service_role_key: str = ""

    # Anthropic API key, used by the ai/ module starting Milestone 5.
    anthropic_api_key: str = ""

    # Origins allowed to call this API. The Next.js dev server by default.
    cors_origins: list[str] = ["http://localhost:3000"]


@lru_cache
def get_settings() -> Settings:
    """Cached so we don't re-read env vars on every request."""
    return Settings()


settings = get_settings()
