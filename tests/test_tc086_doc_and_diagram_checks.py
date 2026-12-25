"""TC-086: scripts/check.sh の空の文書の点検と図の点検（G-041）の通る形と失敗する形。scripts/check.sh から動く（tests.run_tests）。"""
import unittest

from tests.support import TempRepo

DIAGRAM = ".ai/diagrams/flow-fake.md"
HEAD = "# 架空の図 — テスト\n\n"
KEYS = ("- FR: FR-001（架空）", "- ADR: 0013", "- 確かめた M: M2")
MERMAID = "```mermaid\nflowchart LR\n  a --> b\n```\n"


def diagram(keys=KEYS, blocks=MERMAID):
    return HEAD + "".join(k + "\n" for k in keys) + "\n" + blocks


class DocAndDiagramChecks(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo()
        self.addCleanup(self.repo.cleanup)

    def run_with(self, body):
        self.repo.write(DIAGRAM, body)
        return self.repo.check()

    def test_tc086_valid_diagram_passes(self):
        code, err = self.run_with(diagram())
        self.assertEqual(code, 0, err)
        self.assertNotIn("図に", err)
        self.assertNotIn("空の文書", err)

    def test_tc086_diagram_with_other_code_block_passes(self):
        code, err = self.run_with(diagram(blocks=MERMAID + "\n```text\n架空\n```\n"))
        self.assertEqual(code, 0, err)

    def test_tc086_missing_key_line_fails(self):
        for i, key in enumerate(("- FR: ", "- ADR: ", "- 確かめた M: ")):
            with self.subTest(key=key):
                keys = KEYS[:i] + KEYS[i + 1:]
                code, err = self.run_with(diagram(keys=keys))
                self.assertNotEqual(code, 0)
                self.assertIn(f"図に「{key}」の行がない: {DIAGRAM}", err)

    def test_tc086_no_mermaid_block_fails(self):
        code, err = self.run_with(diagram(blocks=MERMAID.replace("```mermaid", "```text")))
        self.assertNotEqual(code, 0)
        self.assertIn(f"図の Mermaid のブロックが 1 つでない（0 個）: {DIAGRAM}", err)

    def test_tc086_two_mermaid_blocks_fails(self):
        code, err = self.run_with(diagram(blocks=MERMAID + "\n" + MERMAID))
        self.assertNotEqual(code, 0)
        self.assertIn(f"図の Mermaid のブロックが 1 つでない（2 個）: {DIAGRAM}", err)

    def test_tc086_empty_document_fails(self):
        for rel in (".ai/fake-empty.md", ".ai/adr/0999-fake-empty.md",
                    ".ai/reviews/fake-empty.md", ".ai/diagrams/fake-empty.md"):
            with self.subTest(path=rel):
                repo = TempRepo()
                self.addCleanup(repo.cleanup)
                repo.write(rel, b"")
                code, err = repo.check()
                self.assertNotEqual(code, 0)
                self.assertIn(f"空の文書: {rel}", err)


if __name__ == "__main__":
    unittest.main()
