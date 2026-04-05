from typing import Annotated
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    db_user: Annotated[str, Field(validation_alias="DB_USER")] = "postgres"
    db_password: Annotated[str, Field(validation_alias="DB_PASSWORD")] = "postgres"
    db_host: Annotated[str, Field(validation_alias="DB_HOST")] = "localhost"
    db_port: Annotated[str, Field(validation_alias="DB_PORT")] = "5432"
    db_name: Annotated[str, Field(validation_alias="DB_NAME")] = "postgres"
    database_url: Annotated[str | None, Field(validation_alias="DB_URL")] = None
    
    secret_key: Annotated[str, Field(validation_alias="SECRET_KEY")] = "secret-key-for-testing"
    algorithm: Annotated[str, Field(validation_alias="ALGORITHM")] = "HS256"
    access_token_expire_minutes: Annotated[int, Field(validation_alias="ACCESS_TOKEN_EXPIRE_MINUTES")] = 30
    otp_digits: Annotated[int, Field(validation_alias="OTP_DIGITS")] = 6
    otp_expire_minutes: Annotated[int, Field(validation_alias="OTP_EXPIRE_MINUTES")] = 15

    @property
    def sqlalchemy_database_url(self) -> str:
        if self.database_url:
            return self.database_url
        return f"postgresql+asyncpg://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
