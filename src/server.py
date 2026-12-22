import sys
from pathlib import Path

# Ajout du dossier src/ au PYTHONPATH pour permettre les imports absolus depuis src/ (config, tools...)
# lors de l'exécution via `uv run mcp dev src/server.py`
sys.path.insert(0, str(Path(__file__).resolve().parent))

from mcp.server.fastmcp import FastMCP
from tools.notes import search_notes
from tools.logs import append_log
from tools.web import fetch_page_md

# Initialisation du serveur FastMCP en mode stdio
mcp = FastMCP("mcp-nexus")

# Enregistrement des outils
@mcp.tool()
def tool_search_notes(query: str, limit: int = 5) -> list[dict]:
    """Cherche dans ALLOWED_NOTES_DIR uniquement (sécurisé contre le path traversal)."""
    return search_notes(query, limit)

@mcp.tool()
def tool_append_log(category: str, content: str) -> str:
    """Ajoute une entrée horodatée en append-only dans logs.csv."""
    return append_log(category, content)

@mcp.tool()
def tool_fetch_page_md(url: str) -> str:
    """Récupère le contenu via httpx avec timeout=10s et bloque les URL locales/privées."""
    return fetch_page_md(url)

def main():
    # Exécution du serveur MCP en mode stdio
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()
