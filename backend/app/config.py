from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    database_url: str
    telegram_bot_token: str
    telegram_bot_username: str
    app_url: str = "http://localhost:5173"
    secret_key: str

settings = Settings()