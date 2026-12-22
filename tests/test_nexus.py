import unittest
from pathlib import Path
from src.tools.notes import search_notes
from src.tools.logs import append_log
from src.tools.web import _is_safe_url, fetch_page_md
from src.config import ALLOWED_NOTES_DIR, LOGS_FILE

class TestMCPNexus(unittest.TestCase):
    def test_search_notes_security(self):
        # Création d'une note de test
        test_note = ALLOWED_NOTES_DIR / "test_note.md"
        test_note.write_text("Ceci est un test de recherche MCP Nexus.", encoding="utf-8")
        
        results = search_notes("MCP Nexus")
        self.assertGreaterEqual(len(results), 1)
        self.assertEqual(results[0]["filename"], "test_note.md")

    def test_append_log(self):
        msg = append_log("test", "Message de test log")
        self.assertIn("log", msg.lower())
        self.assertTrue(LOGS_FILE.exists())

    def test_url_safety(self):
        self.assertFalse(_is_safe_url("http://localhost:8080"))
        self.assertFalse(_is_safe_url("http://127.0.0.1/admin"))
        self.assertFalse(_is_safe_url("http://10.0.0.1/"))
        self.assertFalse(_is_safe_url("http://192.168.1.1/"))
        self.assertTrue(_is_safe_url("https://example.com"))

if __name__ == "__main__":
    unittest.main()
