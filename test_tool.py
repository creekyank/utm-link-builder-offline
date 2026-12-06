import unittest
from pathlib import Path

class TestOfflineTool(unittest.TestCase):
    def test_zero_external_runtime_deps(self):
        html = (Path(__file__).resolve().parent / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("<script src=", html.lower())
        self.assertIn("https://ko-fi.com/creekyank", html)

if __name__ == "__main__":
    unittest.main()
