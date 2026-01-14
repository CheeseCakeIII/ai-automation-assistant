# app/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # переключатель провайдера
    LLM_PROVIDER: str = "stub"  # "stub" | "openai"

    # openai настройки (нужны когда LLM_PROVIDER=openai)
    OPENAI_API_KEY: str = ""
    OPENAI_BASE_URL: str = "https://api.openai.com/v1"
    OPENAI_MODEL: str = "gpt-4o-mini"

    # app
    APP_NAME: str = "AI Automation Assistant"
    ENV: str = "dev"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
print("CONFIG:", "LLM_PROVIDER=", settings.LLM_PROVIDER, "ENV=", settings.ENV)