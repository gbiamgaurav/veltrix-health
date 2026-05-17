from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    supabase_url: str = "https://dummy.supabase.co"
    supabase_anon_key: str = "dummy-anon-key"
    supabase_service_role_key: str = "dummy-service-role-key"

    openai_api_key: str = "sk-dummy"
    openai_realtime_model: str = "gpt-4o-realtime-preview-2024-12-17"

    resend_api_key: str = "re_dummy"
    resend_from_email: str = "onboarding@resend.dev"

    frontend_url: str = "http://localhost:3000"
    app_name: str = "Healthcare AI Voice SaaS"


settings = Settings()
