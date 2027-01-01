"""Documentation integrity checks for this docs-only repository.

Regression context: .github/PULL_REQUEST_TEMPLATE.md linked to
``CONTRIBUTING.md`` relative to ``.github/`` (a 404 on GitHub) and told
contributors to run ``php tests/run-all-tests.php``, which does not exist
here. The docs-quality workflow only checked that a subset of docs/
files exist, so neither defect was caught.

Run: python3 -m unittest discover -s tests
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "#")


def markdown_files():
    return [
        p
        for p in ROOT.rglob("*.md")
        if ".git" not in p.parts and "tests" not in p.parts
    ]


class RelativeLinksTest(unittest.TestCase):
    def test_all_relative_markdown_links_resolve(self):
        broken = []
        for path in markdown_files():
            for match in LINK_RE.finditer(path.read_text(encoding="utf-8", errors="ignore")):
                url = match.group(1).strip("<>")
                if url.startswith(EXTERNAL_PREFIXES):
                    continue
                target = url.split("#", 1)[0]
                if target and not (path.parent / target).exists():
                    broken.append(f"{path.relative_to(ROOT)} -> {url}")
        self.assertEqual([], broken, "Broken relative links:\n" + "\n".join(broken))

    def test_pr_template_points_at_real_contributing_file(self):
        template = (ROOT / ".github" / "PULL_REQUEST_TEMPLATE.md").read_text(encoding="utf-8")
        self.assertIn("../CONTRIBUTING.md", template)
        self.assertTrue((ROOT / "CONTRIBUTING.md").is_file())

    def test_pr_template_test_command_exists(self):
        template = (ROOT / ".github" / "PULL_REQUEST_TEMPLATE.md").read_text(encoding="utf-8")
        self.assertNotIn("run-all-tests.php", template)
        self.assertIn("python3 -m unittest discover -s tests", template)


class DocsSuiteTest(unittest.TestCase):
    def test_workflow_requires_every_docs_file(self):
        workflow = (ROOT / ".github" / "workflows" / "docs-quality.yml").read_text(encoding="utf-8")
        missing = [
            doc.name
            for doc in sorted((ROOT / "docs").glob("*.md"))
            if f'"{doc.name}"' not in workflow
        ]
        self.assertEqual([], missing, f"docs/ files not required by CI: {missing}")


if __name__ == "__main__":
    unittest.main()
