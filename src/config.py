import os
from pathlib import Path

# Répertoire racine du projet
BASE_DIR = Path(__file__).resolve().parent.parent

# Dossier autorisé pour les notes (sécurisé contre le path traversal)
ALLOWED_NOTES_DIR = Path(os.getenv("ALLOWED_NOTES_DIR", BASE_DIR / "data" / "notes"))
ALLOWED_NOTES_DIR.mkdir(parents=True, exist_ok=True)

# Fichier CSV pour les logs
LOGS_FILE = Path(os.getenv("LOGS_FILE", BASE_DIR / "data" / "logs.csv"))
LOGS_FILE.parent.mkdir(parents=True, exist_ok=True)
