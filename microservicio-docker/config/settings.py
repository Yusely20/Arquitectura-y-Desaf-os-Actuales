from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Encapsulates infrastructure credentials dynamically via environment variables."""
    rabbitMqHost: str
    rabbitMqUser: str
    rabbitMqPassword: str
    queueName: str

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()