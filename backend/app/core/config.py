from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Sudan Early Warning System"
    environment: str = "development"
    database_url: str = "postgresql+psycopg2://postgres:postgres@db:5432/early_warning"
    google_weather_api_key: str = ""
    google_weather_base_url: str = "https://weather.googleapis.com/v1"
    cors_origins: str = "http://localhost:5173"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
