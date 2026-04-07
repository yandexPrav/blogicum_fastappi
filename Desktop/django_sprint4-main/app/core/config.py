from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Пока на этапе 1 не подключаем БД, но держим основу для дальнейшего роста.
    app_env: str = "development"
    database_url: str = "sqlite:///./blog.db"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()

