import sys
from pathlib import Path

# 🔹 Ajouter la racine du projet à Python path
sys.path.append(str(Path(__file__).resolve().parent))

# 🔹 Importer le pipeline
from src.pipeline import run_pipeline

if __name__ == "__main__":
    run_pipeline()
