"""TC-085: BONUS 側の手順の文書の「載せてはいけない値が入ったとき」の節の点検（G-032。TC-038 と同じ点検 S-22 の入口）。
本物の文書を一時の場所に写して壊す。"""
import re
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT
from tests.test_tc038_bonus_update_doc import run_check

DOC = ROOT / "docs" / "bonus-update.md"
HEADING = "## 載せてはいけない値が入ったとき"
WORDS = ("ADR 0016", "個人情報", "拒否の一覧", "履歴を書き換え", "失効", "すべての版", "S-23")


class Tc085LeakedValueDoc(unittest.TestCase):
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
        nxt = self.text.find("\n## ", start + 1)
        return start, len(self.text) if nxt < 0 else nxt

    def test_tc085_real_doc_passes(self):
        self.assertEqual(run_check(DOC), (0, "", ""))

    def test_tc085_removing_the_heading_fails(self):
        code, out, err = run_check(self._write(self.text.replace(HEADING + "\n", "")))
        self.assertEqual(code, 1)
        self.assertIn(f": {HEADING}: 節がない", err)

    def test_tc085_removing_a_required_word_from_the_section_fails(self):
        start, end = self._section()
        body = self.text[start:end]
        for w in WORDS:
            with self.subTest(word=w):
                self.assertIn(w, body)
                code, out, err = run_check(self._write(self.text[:start] + body.replace(w, "") + self.text[end:]))
                self.assertEqual(code, 1)
                self.assertIn(f"{w} がない", err)

    def test_tc085_failure_output_has_no_values(self):
        start, end = self._section()
        body = self.text[start:end]
        broken = self.text[:start] + body.replace("失効", "") + self.text[end:]
        code, out, err = run_check(self._write(broken))
        self.assertEqual(code, 1)
        self.assertEqual(out, "")
        pattern = re.compile(r"^.+: " + re.escape(HEADING) + r": (節がない|.+ がない)$")
        for line in err.splitlines():
            self.assertRegex(line, pattern)
            self.assertNotIn("マスターが履歴を書き換えて", line)


if __name__ == "__main__":
    unittest.main()
