from pydantic import BaseSettings

class Settings(BaseSettings):
    database_url: str
    secret_key: str
    algorithm: str
    access_token_expires_minutes: int
    backend_cors_origins: str
    
    class Config:
        env_file = ".env"

settings = Settings()
   