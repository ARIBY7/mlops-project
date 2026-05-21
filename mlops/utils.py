"""
Fonctions utilitaires
"""

import os
import random
import numpy as np
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).parent.parent))
from config import logger


def set_seeds(seed: int = 42):
    """Définir les seeds pour reproducibilité"""
    logger.info(f"🌱 Configuration des seeds (seed={seed})")
    np.random.seed(seed)
    random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)
    logger.debug("✅ Seeds configurés")


def create_directories(dirs: list):
    """Créer plusieurs dossiers"""
    for dir_path in dirs:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
        logger.debug(f"📁 Dossier créé: {dir_path}")