from .base import BaseDTO
from typing import Optional, Any
from datetime import datetime

class ChannelDTO(BaseDTO):
    id: str
    business_id: str
    channel_type: str          # 'whatsapp_cloud_api', 'web_widget', 'voice'
    identifier: str             # phone_number_id o dominio
    is_active: bool = True
    config: Optional[dict] = None
    created_at: str