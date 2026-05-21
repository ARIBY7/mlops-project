"""
Configuration globale du projet MLOps
"""

import logging
import logging.config
import sys
from pathlib import Path

# Chemins de base
BASE_DIR = Path(__file__).parent.absolute()
LOGS_DIR = Path(BASE_DIR, "logs")
LOGS_DIR.mkdir(parents=True, exist_ok=True)

DATA_DIR = Path(BASE_DIR, "data")
DATA_DIR.mkdir(parents=True, exist_ok=True)

MODELS_DIR = Path(BASE_DIR, "models")
MODELS_DIR.mkdir(parents=True, exist_ok=True)

# Configuration du logging
logging_config = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "minimal": {"format": "%(message)s"},
        "detailed": {
            "format": "%(levelname)s %(asctime)s [%(name)s:%(filename)s:%(funcName)s:%(lineno)d]\n%(message)s\n"
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "stream": sys.stdout,
            "formatter": "minimal",
            "level": logging.DEBUG,
        },
        "info": {
            "class": "logging.handlers.RotatingFileHandler",
            "filename": Path(LOGS_DIR, "info.log"),
            "maxBytes": 10485760,
            "backupCount": 10,
            "formatter": "detailed",
            "level": logging.INFO,
        },
        "error": {
            "class": "logging.handlers.RotatingFileHandler",
            "filename": Path(LOGS_DIR, "error.log"),
            "maxBytes": 10485760,
            "backupCount": 10,
            "formatter": "detailed",
            "level": logging.ERROR,
        },
    },
    "root": {
        "handlers": ["console", "info", "error"],
        "level": logging.INFO,
        "propagate": True,
    },
}

logging.config.dictConfig(logging_config)
logger = logging.getLogger()

# MLflow
# MODEL_REGISTRY = Path(BASE_DIR, "mlruns")
# MODEL_REGISTRY.mkdir(parents=True, exist_ok=True)
# MLFLOW_TRACKING_URI = "file://" + str(MODEL_REGISTRY.absolute())

# Paramètres
RANDOM_SEED = 42
DEFAULT_EPOCHS = 10
DEFAULT_BATCH_SIZE = 32
DEFAULT_LEARNING_RATE = 0.001
DRIFT_DETECTION_THRESHOLD = 0.05

logger.info("✅ Configuration chargée")
logger.info(f"📂 Base: {BASE_DIR}")
logger.info(f"📊 Logs: {LOGS_DIR}")