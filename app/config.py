from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    REDIS_URL: str = "redis://localhost:6379/0"
    DB_URL: str = "sqlite://db.sqlite3"

    class Config:
        env_file = ".env"


settings = Settings()


TORTOISE_ORM = {
    "connections": {
        "default": settings.DB_URL,
    },
    "apps": {
        "models": {
            "models": ["app.models"],
            "default_connection": "default",
        }
    },
}
