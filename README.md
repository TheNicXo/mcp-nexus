# mcp-nexus 🚀

Serveur MCP (Model Context Protocol) local hautement sécurisé développé avec **FastMCP** et **uv**. Il permet aux assistants IA (Cline, Claude Desktop, etc.) d'interagir de manière contrôlée avec votre environnement local (recherche dans les notes, journalisation d'événements et récupération sécurisée de pages web).

---

## 🏛️ Architecture

```mermaid
graph TD
    Client["Client IDE (Cline / Claude Desktop)"] -->|Transport stdio| Server["FastMCP Server (src/server.py)"]
    Server --> T1["search_notes"]
    Server --> T2["append_log"]
    Server --> T3["fetch_page_md"]

    T1 -->|Vérification de sécurité| Notes["Notes (ALLOWED_NOTES_DIR)"]
    T2 -->|Append-only CSV| Logs["Logs (logs.csv)"]
    T3 -->|Filtre anti-SSRF| Web["Web (HTTPX Client)"]

```

---

## 🛠️ Outils Disponibles

| Outil | Description | Entrées (`inputs`) | Sortie (`output`) | Garde-fous de Sécurité |
| :--- | :--- | :--- | :--- | :--- |
| **`search_notes`** | Cherche dans les notes markdown/texte du dossier autorisé. | `query` (str)<br>`limit` (int, def: 5) | `list[dict]` (fichiers, chemins, extraits) | Restriction stricte à `ALLOWED_NOTES_DIR` (Anti Path Traversal). |
| **`append_log`** | Ajoute une entrée horodatée dans le fichier CSV des logs. | `category` (str)<br>`content` (str) | `str` (message de confirmation) | Écriture exclusive en mode *append-only* (`csv.writer`). |
| **`fetch_page_md`** | Récupère le contenu d'une page Web via `httpx`. | `url` (str) | `str` (contenu textuel brut) | Timeout de 10s + Blocage strict des IP locales/privées (Anti SSRF & Loopback). |

---

## ⚙️ Installation & Lancement avec `uv`

1. **Cloner et installer les dépendances** :
   ```bash
   git clone https://github.com/votre-username/mcp-nexus.git
   cd mcp-nexus
   uv sync
   ```

2. **Lancer le serveur en mode dev (MCP Inspector)** :
   ```bash
   uv run mcp dev src/server.py
   ```

3. **Exécuter les tests unitaires** :
   ```bash
   uv run python -m unittest tests/test_nexus.py
   ```

---

## 🔌 Configuration pour Cline / Claude Desktop (`mcp_config.json`)

Ajoutez le bloc suivant dans votre fichier de configuration MCP (`mcp_config.json`) :

```json
{
  "mcpServers": {
    "mcp-nexus": {
      "command": "uv",
      "args": [
        "run",
        "--directory",
        "/chemin/absolu/vers/mcp-nexus",
        "python",
        "src/server.py"
      ]
    }
  }
}
```
