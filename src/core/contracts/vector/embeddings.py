from abc import ABC, abstractmethod
from typing import List

class EmbeddingProvider(ABC):
    """
    Contrato para cualquier proveedor de embeddings.
    En la infraestructura se implementará con Gemini, Vertex AI, etc.
    """
    @abstractmethod
    def embed(self, text: str) -> List[float]:
        """
        Devuelve el vector de embedding para el texto dado.
        """
        ...