import csv
from datetime import datetime
from config import LOGS_FILE

def append_log(category: str, content: str) -> str:
    """
    Ajoute une entrée horodatée en append-only dans logs.csv.

    Args:
        category: La catégorie du log (ex: 'info', 'error', 'action').
        content: Le contenu ou message du log.

    Returns:
        Un message de confirmation avec l'horodatage et le chemin du fichier de log.
    """
    timestamp = datetime.now().isoformat()
    
    file_exists = LOGS_FILE.exists() and LOGS_FILE.stat().st_size > 0

    with open(LOGS_FILE, mode="a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp", "category", "content"])
        writer.writerow([timestamp, category, content])

    return f"Log ajouté avec succès à {timestamp} dans {LOGS_FILE.name} [catégorie: {category}]"
