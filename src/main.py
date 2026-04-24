from fastapi import FastAPI
from src.shared.config import settings
from src.shared.logging import get_logger
from src.shared.error_handlers import setup_exception_handlers
from src.api.routers import health

logger = get_logger("main")

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    docs_url="/docs",
    redoc_url="/redoc",
)

# Configurar manejadores de excepciones
setup_exception_handlers(app)

# Incluir routers básicos
app.include_router(health.router)

@app.on_event("startup")
async def startup_event():
    logger.info(f"🚀 Aethelgard API iniciada en modo {'DEBUG' if settings.LOG_LEVEL=='DEBUG' else 'PROD'}")
    logger.info(f"ChromaDB path: {settings.CHROMA_PATH}")
    logger.info(f"Database URL: {settings.DATABASE_URL}")

@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Aethelgard API shutting down...")

@app.get("/")
async def root():
    return {"message": "Aethelgard API - Sistema de agentes", "docs": "/docs"}