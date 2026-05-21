"""Script de démonstration MLOps"""

import numpy as np
import pandas as pd
from config import logger
from mlops.utils import set_seeds


def main():
    logger.info("=" * 80)
    logger.info("🎬 DÉMONSTRATION MLOPS")
    logger.info("=" * 80)
    
    # Configuration
    set_seeds(42)
    
    # Étape 1: Génération de données
    logger.info("\n📊 ÉTAPE 1 : Génération de données")
    n_samples = 1000
    n_features = 10
    
    X = np.random.randn(n_samples, n_features)
    y = np.random.randint(0, 3, n_samples)
    
    logger.info(f"✅ Données créées: {n_samples} échantillons, {n_features} features")
    
    # Étape 2: DataFrame
    logger.info("\n📊 ÉTAPE 2 : Création du DataFrame")
    columns = [f'feature_{i}' for i in range(n_features)]
    df = pd.DataFrame(X, columns=columns)
    df['target'] = y
    
    logger.info(f"✅ DataFrame: {df.shape}")
    
    # Étape 3: Statistiques
    logger.info("\n📊 ÉTAPE 3 : Statistiques")
    logger.info(f"  ↳ Mean: {df['feature_0'].mean():.3f}")
    logger.info(f"  ↳ Std: {df['feature_0'].std():.3f}")
    
    # Étape 4: Logs de test
    logger.info("\n📝 ÉTAPE 4 : Test des niveaux de logs")
    logger.warning("⚠️ Ceci est un WARNING de test")
    logger.error("❌ Ceci est une ERROR de test")
    
    logger.info("\n" + "=" * 80)
    logger.info("✅ DÉMONSTRATION TERMINÉE")
    logger.info("=" * 80)
    logger.info("\n📊 Vérifiez les logs dans:")
    logger.info("  ↳ logs/info.log")
    logger.info("  ↳ logs/error.log")


if __name__ == "__main__":
    main()