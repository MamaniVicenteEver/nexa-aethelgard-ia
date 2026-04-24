from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class BaseDTO(BaseModel):
    """Base para todos los DTOs de contratos. No usa ORM."""
    class Config:
        from_attributes = True  # permitirá leer desde objetos ORM si los hay, pero no es obligatorio