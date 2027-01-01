import unittest
from pydantic import ValidationError
from app.core.config import Settings

class FrontendURLTests(unittest.TestCase):
    def test_frontend_links_reject_embedded_credentials(self):
        for url in ("https://user:password@example.com", "https://user@example.com", "https://:password@example.com"):
            with self.subTest(url=url), self.assertRaises(ValidationError):
                Settings(_env_file=None, FRONTEND_URL=url)
        self.assertEqual(Settings(_env_file=None, FRONTEND_URL="https://example.com").FRONTEND_URL, "https://example.com")
