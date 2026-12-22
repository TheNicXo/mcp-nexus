from pathlib import Path
from config import ALLOWED_NOTES_DIR

def search_notes(query: str, limit: int = 5) -> list[dict]:
    """
    Cherche dans ALLOWED_NOTES_DIR uniquement (sécurise contre le path traversal).
    Recherche les occurrences de la requête dans les fichiers texte (.txt, .md).

    Args:
        query: Terme ou chaîne à rechercher dans les notes.
        limit: Nombre maximum de résultats à retourner (défaut: 5).

    Returns:
        Une liste de dictionnaires contenant le nom du fichier, le chemin relatif et les extraits/correspondances.
    """
    results: list[dict] = []
    if not query or not ALLOWED_NOTES_DIR.exists():
        return results

    # Sécurisation stricte : résolution et vérification du dossier racine autorisé
    base_path = ALLOWED_NOTES_DIR.resolve()

    for file_path in base_path.glob("**/*"):
        if file_path.is_file() and file_path.suffix.lower() in (".txt", ".md", ".json"):
            # Sécurité anti-path traversal supplémentaire
            try:
                resolved_file = file_path.resolve()
                if not resolved_file.is_relative_to(base_path):
                    continue
            except ValueError:
                continue

            try:
                content = file_path.read_text(encoding="utf-8", errors="ignore")
                if query.lower() in content.lower():
                    # Calcul du chemin relatif par rapport à ALLOWED_NOTES_DIR
                    rel_path = file_path.relative_to(base_path)
                    
                    # Extraction d'un court extrait autour de la requête
                    idx = content.lower().find(query.lower())
                    start = max(0, idx - 50)
                    end = min(len(content), idx + len(query) + 50)
                    snippet = content[start:end].replace("\n", " ")

                    results.append({
                        "filename": file_path.name,
                        "path": str(rel_path),
                        "snippet": f"...{snippet}..."
                    })

                    if len(results) >= limit:
                        break
            except Exception:
                continue

    return results
