from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # General
    APP_NAME: str = "Aethelgard"
    APP_VERSION: str = "0.1.0"
    LOG_LEVEL: str = "INFO"

    # ChromaDB (acceso directo)
    CHROMA_PATH: str = "./data/chroma_db"

    # PostgreSQL (solo lectura de metadatos de Nexa)
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/nexa_db"

    # Redis (para sesiones de agentes ADK)
    REDIS_DSN: str = "redis://localhost:6379"

    # Google AI (Gemini Embedding y futuro LLM si se usa)
    GEMINI_API_KEY: str = ""
    GEMINI_EMBEDDING_MODEL: str = "gemini-embedding-2-preview"

    # DeepSeek (LLM principal para agentes)
    DEEPSEEK_API_KEY: str = ""
    DEEPSEEK_BASE_URL: str = "https://api.deepseek.com"
    DEEPSEEK_CHAT_MODEL: str = "deepseek-chat"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()