from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Todo API"

    SCYLLA_HOST: str
    SCYLLA_PORT: int
    SCYLLA_KEYSPACE: str

    REDIS_HOST: str
    REDIS_PORT: int

    CACHE_TTL: int = 60

    class Config:
        env_file = ".env"


settings = Settings()
