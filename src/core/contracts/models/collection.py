from .base import BaseDTO

class CollectionDTO(BaseDTO):
    id: str
    name: str
    type: str              # 'catalog' o 'document'
    document_count: int = 0
    total_chunks: int = 0
    created_at: str