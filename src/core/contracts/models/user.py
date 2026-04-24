from .base import BaseDTO
from typing import Optional

class UserDTO(BaseDTO):
    id: str
    email: str
    full_name: str
    created_at: str  # ISO string, evitamos datetime para no forzar dependencias de zona horaria