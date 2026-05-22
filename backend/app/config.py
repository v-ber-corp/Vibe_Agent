from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    ALLOWED_ORIGINS: str = "http://localhost:3000"
    BACKEND_PORT: int = 8000
    AGENTS_DIR: str = "./agents"

    class Config:
        env_file = ".env"

settings = Settings()