"""
Script pour créer automatiquement tous les fichiers du projet MLOps
Exécuter avec: python setup_project.py
"""

from pathlib import Path

print("🚀 Création automatique du projet MLOps...")

# Créer les dossiers
folders = [
    "mlops", "tests", "data/raw", "data/processed", 
    "models", "logs", "notebooks", ".github/workflows"
]

for folder in folders:
    Path(folder).mkdir(parents=True, exist_ok=True)
    print(f"✅ Dossier: {folder}")

# Créer .gitkeep
for folder in ["data/raw", "data/processed", "models"]:
    Path(f"{folder}/.gitkeep").touch()

print("\n📝 Création des fichiers...")

# requirements.txt
Path("requirements.txt").write_text("""# Core ML libraries
numpy==1.24.3
pandas==2.0.3
scikit-learn==1.3.0

# MLOps tools
mlflow==2.8.1

# Monitoring
scipy==1.11.0

# Testing
pytest==7.4.3
pytest-cov==4.1.0
""")
print("✅ requirements.txt")

# .gitignore
Path(".gitignore").write_text("""__pycache__/
*.py[cod]
venv/
logs/*.log
models/*
!models/.gitkeep
mlruns/
.vscode/
.idea/
""")
print("✅ .gitignore")

print("\n🎉 TERMINÉ!")
print("\n📋 Prochaines étapes:")
print("1. Installez les dépendances: pip install -r requirements.txt")
print("2. Dites-moi 'fichiers créés' pour que je vous donne la suite!")