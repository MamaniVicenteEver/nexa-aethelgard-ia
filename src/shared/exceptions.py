class AethelgardException(Exception):
    """Excepción base para la lógica de negocio de Aethelgard."""
    def __init__(self, message: str, code: str = "INTERNAL_ERROR", status_code: int = 500):
        self.message = message
        self.code = code
        self.status_code = status_code
        super().__init__(self.message)

class CollectionNotFoundError(AethelgardException):
    def __init__(self, collection_id: str):
        super().__init__(
            message=f"Colección no encontrada: {collection_id}",
            code="COLLECTION_NOT_FOUND",
            status_code=404
        )

class VectorSearchError(AethelgardException):
    def __init__(self, message: str = "Error en búsqueda vectorial"):
        super().__init__(message, code="VECTOR_SEARCH_ERROR", status_code=502)

class LLMGenerationError(AethelgardException):
    def __init__(self, message: str = "Error generando respuesta"):
        super().__init__(message, code="LLM_GENERATION_ERROR", status_code=502)