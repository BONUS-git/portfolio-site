"""TC-083: compare.md の M2 のデザインレビューの直しの指示の表の形（行 0 は通る。行があれば実在する PNG と 未・済み の記録）。
本物を一時の場所に写して壊す。偽の PNG だけを使う。"""
import shutil
import tempfile
import unittest
from pathlib import Path

from tests import check_design
from tests.support import ROOT
from tests.test_tc061_compare_shape import FAKE_PNG

COMPARE = ".ai/design/compare.md"
MOCK = ".ai/design/mock/ac-timeline"
TC = "TC-083"
HEADER_ROW = "| 指示 | 直した画面 | スクリーンショット | 確かめた記録 |\n|---|---|---|---|\n"


class Tc083M2RevisionRows(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        shutil.copytree(ROOT / MOCK, self.repo / MOCK)
        self.text = (ROOT / COMPARE).read_text(encoding="utf-8")
        (self.repo / COMPARE).write_text(self.text, encoding="utf-8")

    def _check(self, text):
        (self.repo / COMPARE).write_text(text, encoding="utf-8")
        return check_design.check_revisions(self.repo)

    def _with_row(self, shot, record="未"):
        return self.text.replace(HEADER_ROW, HEADER_ROW + f"| 余白を直す | Overview | {shot} | {record} |\n")

    def _put(self, name, data=FAKE_PNG):
        path = self.repo / ".ai/design/shots" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def test_tc083_real_passes_with_zero_rows(self):
        self.assertIn(HEADER_ROW, self.text)
        self.assertEqual(check_design.check_revisions(ROOT), [])
        self.assertEqual(check_design.check_revisions(self.repo), [])

    def test_tc083_row_with_fake_png_passes_for_both_records(self):
        self._put("fix-1.png")
        for record in ("未", "済み"):
            with self.subTest(record=record):
                self.assertEqual(self._check(self._with_row("shots/fix-1.png", record)), [])

    def test_tc083_missing_or_non_png_fails(self):
        bad = f"{TC}: {COMPARE}: スクリーンショットが決まった形でないか実在する PNG でない"
        self.assertEqual(self._check(self._with_row("shots/none.png")), [bad])
        self._put("text.png", b"not a png")
        self.assertEqual(self._check(self._with_row("shots/text.png")), [bad])

    def test_tc083_bad_path_forms_fail(self):
        self._put("x.png")
        (self.repo / ".ai/design/shots/sub").mkdir()
        self._put("sub/y.png")
        (self.repo / ".ai/design/other").mkdir()
        (self.repo / ".ai/design/other/x.png").write_bytes(FAKE_PNG)
        bad = f"{TC}: {COMPARE}: スクリーンショットが決まった形でないか実在する PNG でない"
        for shot in ("shots/../x.png", "other/x.png", "shots/sub/y.png"):
            with self.subTest(shot=shot):
                self.assertEqual(self._check(self._with_row(shot)), [bad])

    def test_tc083_unknown_record_fails(self):
        self._put("fix-1.png")
        problems = self._check(self._with_row("shots/fix-1.png", "確認中"))
        self.assertEqual(problems, [f"{TC}: {COMPARE}: 確かめた記録が未・済みのどちらでもない"])

    def test_tc083_missing_subsection_or_changed_header_fails(self):
        problems = self._check(self.text.replace("### 直しの指示", "### 指示"))
        self.assertEqual(problems, [f"{TC}: {COMPARE}: 直しの指示の小節がちょうど 1 つでない"])
        problems = self._check(self.text.replace("| 確かめた記録 |", "| 記録 |"))
        self.assertEqual(problems, [f"{TC}: {COMPARE}: 直しの指示の表の見出しが決まった列でない"])


if __name__ == "__main__":
    unittest.main()
