from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    openai_api_key: str
    chroma_persist_directory: str = "./data/chroma"
    log_directory: str = "./logs"
    upload_directory: str = "./uploads"
    chunk_size: int = 1000
    chunk_overlap: int = 200
    
    class Config:
        env_file = ".env"

settings = Settings()
