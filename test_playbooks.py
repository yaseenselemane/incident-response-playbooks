"""Checks that every playbook has the same steps and that links between files work."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).parent
PLAYBOOKS = sorted((ROOT / "playbooks").glob("*.md"))
STEPS = ["1. Confirm", "2. Find who else is affected", "3. Contain", "4. Recover", "5. Close", "Escalate if"]


class Tests(unittest.TestCase):
    def test_every_playbook_has_the_same_steps(self):
        self.assertEqual(len(PLAYBOOKS), 4)
        for path in PLAYBOOKS:
            text = path.read_text(encoding="utf-8")
            with self.subTest(path.name):
                self.assertEqual(re.findall(r"^## (.+)$", text, re.M), STEPS)
                self.assertIn("**Use this when**", text)

    def test_links_between_files_work(self):
        for path in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\((?!https?:)([^)#]+)", path.read_text(encoding="utf-8")):
                with self.subTest(file=path.name, link=link):
                    self.assertTrue((path.parent / link).exists())

    def test_readme_lists_every_playbook(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for path in PLAYBOOKS:
            self.assertIn(f"playbooks/{path.name}", readme)


if __name__ == "__main__":
    unittest.main()
