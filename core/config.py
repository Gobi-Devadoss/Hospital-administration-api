from pydantic_settings import BaseSettings
from pydantic import Extra

class Settings(BaseSettings):
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    model_config = {"env_file": ".env", "extra": "ignore"}

settings = Settings()