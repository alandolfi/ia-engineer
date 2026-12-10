from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    docs_path: str = "doc.json"
    max_concurrent: int = 5

settings = Settings() 