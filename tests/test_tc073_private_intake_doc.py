"""TC-073: BONUS 側の手順の文書の「作業の枝と取り込みの依頼」の節が、送り先を非公開の受け取りの置き場とする点検
（G-021。TC-038 と同じ点検 S-22 の入口）。本物の文書を一時の場所に写して壊す。"""
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT
from tests.test_tc038_bonus_update_doc import run_check

DOC = ROOT / "docs" / "bonus-update.md"
HEADING = "## 作業の枝と取り込みの依頼"
WORDS = ("非公開の受け取りの置き場", "ADR 0014", "OQ-026")


class Tc073PrivateIntakeDoc(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.text = DOC.read_text(encoding="utf-8")

    def _write(self, text):
        p = self.tmp / "bonus-update.md"
        p.write_text(text, encoding="utf-8")
        return p

    def _section(self):
        start = self.text.index(HEADING + "\n")
        end = self.text.index("\n## ", start + 1)
        return start, end

    def test_tc073_real_doc_passes(self):
        self.assertEqual(run_check(DOC), (0, "", ""))

    def test_tc073_removing_a_required_word_from_the_section_fails(self):
        start, end = self._section()
        body = self.text[start:end]
        for w in WORDS:
            with self.subTest(word=w):
                self.assertIn(w, body)
                code, out, err = run_check(self._write(self.text[:start] + body.replace(w, "") + self.text[end:]))
                self.assertEqual(code, 1)
                self.assertIn(f"{HEADING}: {w} がない", err)

    def test_tc073_doc_does_not_point_at_the_replaced_adr(self):
        self.assertNotIn("ADR 0007", self.text)

    def test_tc073_section_says_the_master_moves_approved_updates(self):
        start, end = self._section()
        body = self.text[start:end]
        self.assertIn("移し", body)
        self.assertIn("マスター", body)


if __name__ == "__main__":
    unittest.main()
