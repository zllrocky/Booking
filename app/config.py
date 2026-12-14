from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import EmailStr
from pathlib import Path

class Settings(BaseSettings):
    DB_HOST: str
    DB_PORT: int
    DB_USER: str
    DB_PASS: str
    DB_NAME: str

    @property
    def DATABASE_URL(self):
        return (f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}"
                f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}")


    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    STRIPE_SECRET_KEY: str
    STRIPE_WEBHOOK_SECRET: str

    REDIS_HOST: str
    REDIS_PORT: int

    SMTP_USER: EmailStr
    SMTP_HOST: str
    SMTP_PORT: int
    SMTP_PASS: str

    model_config = SettingsConfigDict(
        env_file=Path(__file__).parent.parent / ".env"
    )

settings = Settings()
