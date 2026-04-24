from src.shared.config import settings
from src.infrastructure.databases.chroma.vector_store_impl import ChromaVectorStore
from src.infrastructure.databases.postgres.collection_repository_impl import PostgresCollectionRepository
from src.infrastructure.ai.gemini_embedding_impl import GeminiEmbeddingProvider
from src.infrastructure.ai.deepseek_llm_impl import DeepSeekLLMClient

class Container:
    _chroma_store: ChromaVectorStore = None
    _postgres_repo: PostgresCollectionRepository = None
    _embedding_provider: GeminiEmbeddingProvider = None
    _llm_client: DeepSeekLLMClient = None

    @classmethod
    def get_chroma_store(cls) -> ChromaVectorStore:
        if cls._chroma_store is None:
            cls._chroma_store = ChromaVectorStore(persist_directory=settings.CHROMA_PATH)
        return cls._chroma_store

    @classmethod
    def get_postgres_repo(cls) -> PostgresCollectionRepository:
        if cls._postgres_repo is None:
            cls._postgres_repo = PostgresCollectionRepository(database_url=settings.DATABASE_URL)
        return cls._postgres_repo

    @classmethod
    def get_embedding_provider(cls) -> GeminiEmbeddingProvider:
        if cls._embedding_provider is None:
            cls._embedding_provider = GeminiEmbeddingProvider(api_key=settings.GEMINI_API_KEY)
        return cls._embedding_provider

    @classmethod
    def get_llm_client(cls) -> DeepSeekLLMClient:
        if cls._llm_client is None:
            cls._llm_client = DeepSeekLLMClient(api_key=settings.DEEPSEEK_API_KEY, base_url=settings.DEEPSEEK_BASE_URL)
        return cls._llm_client