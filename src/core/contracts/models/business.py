from .base import BaseDTO
from typing import Optional

class BusinessDTO(BaseDTO):
    id: str
    user_id: str
    business_name: str
    business_type: str
    description: Optional[str] = None
    purpose: Optional[str] = None
    vision: Optional[str] = None
    target_audience: Optional[str] = None
    tone_of_voice: Optional[str] = None
    special_instructions: Optional[str] = None
    created_at: str