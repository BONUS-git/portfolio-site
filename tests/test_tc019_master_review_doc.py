"""docs/bonus-update.md の「マスターが確かめる項目と範囲」の節（TC-019）。"""
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT
from tests.test_tc038_bonus_update_doc import DOC, run_check

HEADING = "## マスターが確かめる項目と範囲"
WORDS = ("C3", "C6", "C7", "OQ-005", "すべての更新")


class Tc019MasterReviewDoc(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "bonus-update.md"
        self.text = DOC.read_text(encoding="utf-8")

    def _check(self, text):
        self.path.write_text(text, encoding="utf-8")
        return run_check(self.path)

    def test_tc019_real_doc_has_the_section(self):
        self.assertEqual(run_check(DOC), (0, "", ""))
        body = self.text.split(HEADING + "\n", 1)[1]
        for w in WORDS:
            self.assertIn(w, body)

    def test_tc019_removing_the_section_fails(self):
        code, out, err = self._check(self.text.replace(HEADING + "\n", ""))
        self.assertEqual(code, 1)
        self.assertIn(f": {HEADING}: 節がない", err)

    def test_tc019_removing_an_item_or_scope_fails(self):
        head, body = self.text.split(HEADING + "\n", 1)
        for w in WORDS:
            with self.subTest(word=w):
                code, out, err = self._check(head + HEADING + "\n" + body.replace(w, ""))
                self.assertEqual(code, 1)
                self.assertIn(f"{w} がない", err)


if __name__ == "__main__":
    unittest.main()
