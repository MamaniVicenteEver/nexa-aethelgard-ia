from .base import BaseDTO

class DocumentDTO(BaseDTO):
    id: str
    collection_id: str
    original_filename: str
    mime_type: str
    status: str             # 'pending', 'processing', 'ready', 'failed'
    chunks_count: int = 0
    created_at: str