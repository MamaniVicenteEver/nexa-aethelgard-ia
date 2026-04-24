from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from src.shared.exceptions import AethelgardException
from src.shared.logging import get_logger

logger = get_logger("error_handlers")

def setup_exception_handlers(app: FastAPI):
    @app.exception_handler(AethelgardException)
    async def aethelgard_exception_handler(request: Request, exc: AethelgardException):
        logger.warning(f"Domain Error: {exc.message}", extra={"code": exc.code})
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": True, "code": exc.code, "message": exc.message}
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        logger.warning("Validation Error", extra={"details": exc.errors()})
        return JSONResponse(
            status_code=422,
            content={"error": True, "code": "VALIDATION_ERROR", "message": "Datos de entrada inválidos."}
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        logger.error(f"Unhandled Server Error: {str(exc)}", exc_info=True)
        return JSONResponse(
            status_code=500,
            content={"error": True, "code": "SYSTEM_FAILURE", "message": "Error interno del servidor."}
        )