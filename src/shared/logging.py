import logging
from logging.handlers import TimedRotatingFileHandler
import json
import os
from datetime import datetime, timezone
from src.shared.config import settings

LOGS_DIR = os.path.join(os.getcwd(), "logs")
os.makedirs(LOGS_DIR, exist_ok=True)

class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_record = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "module": record.module,
            "message": record.getMessage(),
        }
        # Inyectar IDs de contexto si existen (útil para traceo futuro)
        if hasattr(record, 'collection_id'):
            log_record['collection_id'] = record.collection_id
        if hasattr(record, 'session_id'):
            log_record['session_id'] = record.session_id

        if record.exc_info:
            log_record["traceback"] = self.formatException(record.exc_info)

        return json.dumps(log_record)

def get_logger(name: str = "aethelgard"):
    logger = logging.getLogger(name)

    if not logger.handlers:
        level = logging.DEBUG if settings.LOG_LEVEL == "DEBUG" else logging.INFO
        logger.setLevel(level)
        formatter = JSONFormatter()

        # 1. Consola (stdout para entornos containerizados)
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        # 2. Archivo general con rotación diaria (7 días)
        info_file = os.path.join(LOGS_DIR, "app.log")
        info_handler = TimedRotatingFileHandler(info_file, when="D", interval=1, backupCount=7)
        info_handler.setLevel(logging.INFO)
        info_handler.setFormatter(formatter)
        logger.addHandler(info_handler)

        # 3. Archivo de errores (solo ERROR+)
        error_file = os.path.join(LOGS_DIR, "error.log")
        error_handler = logging.FileHandler(error_file)
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(formatter)
        logger.addHandler(error_handler)

    return logger