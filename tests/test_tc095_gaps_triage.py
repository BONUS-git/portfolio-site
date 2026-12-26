"""gaps の整理の点検（TC-095）。本物の文書を一時の場所に写して壊す。"""
import tempfile
import unittest
from pathlib import Path

from tests.check_process_docs import GAPS, check_gaps_triage
from tests.support import ROOT

MARKS = ("決定", "暫定", "残りはない", "[外待ち]", "OQ-001", "ADR 0001", "FR-001", "TC-001", "PS-001")
FAKE_REASON = "架空の理由の文"
FAKE_ORIGIN = "架空の出どころ"


class Tc095GapsTriage(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.text = (ROOT / GAPS).read_text(encoding="utf-8")

    def _check(self, text):
        dst = self.tmp / GAPS
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(text, encoding="utf-8")
        return check_gaps_triage(self.tmp)

    def _with_row(self, row):
        return self.text.rstrip("\n") + "\n" + row + "\n"

    def test_tc095_real_gaps_pass(self):
        self.assertEqual(self._check(self.text), [])

    def test_tc095_m2_row_without_mark_fails_and_state_column_does_not_count(self):
        problems = self._check(self._with_row(f"| G-999 | 暫定 | M2 | {FAKE_REASON} | {FAKE_ORIGIN} |"))
        self.assertEqual(problems, [f"{GAPS}: G-999: 整理の印がない"])
        out = "\n".join(problems)
        self.assertNotIn(FAKE_REASON, out)
        self.assertNotIn(FAKE_ORIGIN, out)

    def test_tc095_each_mark_in_reason_or_origin_passes(self):
        for mark in MARKS:
            with self.subTest(mark=mark, column="reason"):
                row = f"| G-999 | 後回し | M2 | {FAKE_REASON}{mark} | {FAKE_ORIGIN} |"
                self.assertEqual(self._check(self._with_row(row)), [])
            with self.subTest(mark=mark, column="origin"):
                row = f"| G-999 | 後回し | M2 | {FAKE_REASON} | {FAKE_ORIGIN}{mark} |"
                self.assertEqual(self._check(self._with_row(row)), [])

    def test_tc095_m3_row_without_mark_passes(self):
        row = f"| G-999 | 後回し | M3 | {FAKE_REASON} | {FAKE_ORIGIN} |"
        self.assertEqual(self._check(self._with_row(row)), [])

    def test_tc095_row_with_wrong_column_count_fails(self):
        problems = self._check(self._with_row(f"| G-999 | 後回し | M2 | {FAKE_REASON} |"))
        self.assertEqual(problems, [f"{GAPS}: G-999: 列の数が 5 でない"])

    def test_tc095_g075_without_marks_fails(self):
        lines = self.text.splitlines()
        hits = [i for i, ln in enumerate(lines) if ln.startswith("| G-075 |")]
        self.assertEqual(len(hits), 1)
        lines[hits[0]] = f"| G-075 | 後回し | M2 | {FAKE_REASON} | {FAKE_ORIGIN} |"
        problems = self._check("\n".join(lines) + "\n")
        self.assertEqual(problems, [f"{GAPS}: G-075: 整理の印がない"])


if __name__ == "__main__":
    unittest.main()
