from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Server Configuration
    PORT: int = Field(...)
    API_PREFIX: str = Field(...)

    # API Configuration
    POSTGRES_DRIVER: str = Field(...)
    POSTGRES_HOST: str = Field(...)
    POSTGRES_PORT: int = Field(...)
    POSTGRES_DB: str = Field(...)
    POSTGRES_USER: str = Field(...)
    POSTGRES_PASSWORD: str = Field(...)

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

    def get_url_db(self):
        return f"{self.POSTGRES_DRIVER}://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"


settings = Settings()
