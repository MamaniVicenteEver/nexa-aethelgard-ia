from .base import BaseDTO

class BusinessCollectionDTO(BaseDTO):
    id: str
    business_id: str
    collection_id: str
    created_at: str