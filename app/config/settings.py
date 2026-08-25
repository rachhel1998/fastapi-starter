from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Fast Api Starter"
    SERVER_PORT: int = 8000
    SERVER_HOST: str = "0.0.0.0"
    DATABASE_URL: str
    XAI_API_KEY: str
    TWILIO_ACCOUNT_SID: str
    TWILIO_AUTH_TOKEN: str
    TWILIO_PHONE_NUMBER: str

    model_config = SettingsConfigDict(
            env_file=".env.local",
            env_file_encoding="utf-8",
            env_file_ignore_missing=True,
            extra="ignore"
    )
    
settings = Settings()