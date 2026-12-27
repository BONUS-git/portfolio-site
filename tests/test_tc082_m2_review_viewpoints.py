"""TC-082: compare.md の M2 のデザインレビューの観点の表が REQ-134〜REQ-139 をちょうど 1 回ずつ持ち、
判定の列が 未・よい・直す のどれか。TC-061 の 12 行の点検を崩さない。
本物を一時の場所に写して壊す。偽の PNG だけを使う。"""
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from tests import check_design
from tests.support import ROOT
from tests.test_tc061_compare_shape import FAKE_PNG, pending, run_cli

COMPARE = ".ai/design/compare.md"
MOCK = ".ai/design/mock/ac-timeline"
TC = "TC-082"


class Tc082M2ReviewViewpoints(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        shutil.copytree(ROOT / MOCK, self.repo / MOCK)
        shutil.copy(ROOT / ".ai/design/notes.md", self.repo / ".ai/design/notes.md")
        self.text = (ROOT / COMPARE).read_text(encoding="utf-8")
        (self.repo / COMPARE).write_text(self.text, encoding="utf-8")

    def _check(self, text):
        (self.repo / COMPARE).write_text(text, encoding="utf-8")
        return check_design.check_review(self.repo)

    def _row(self, req):
        return next(x for x in self.text.splitlines() if x.startswith("| ") and f" | {req} | " in x)

    def test_tc082_real_passes_with_six_rows(self):
        self.assertEqual(check_design.check_review(ROOT), [])
        self.assertEqual(check_design.check_review(self.repo), [])
        rows = [x for x in self.text.splitlines() if re.match(r"\| .* \| REQ-13[4-9] \| ", x)]
        self.assertEqual(len(rows), 6)

    def test_tc082_missing_row_fails(self):
        problems = self._check(self.text.replace(self._row("REQ-137") + "\n", ""))
        self.assertEqual(problems, [f"{TC}: {COMPARE}: REQ-137: 行が欠けている"])

    def test_tc082_duplicate_row_fails(self):
        row = self._row("REQ-135")
        problems = self._check(self.text.replace(row + "\n", row + "\n" + row + "\n"))
        self.assertEqual(problems, [f"{TC}: {COMPARE}: REQ-135: 行が重なっている"])

    def test_tc082_verdict_values(self):
        row = self._row("REQ-136")
        for ok in ("よい", "直す"):
            with self.subTest(verdict=ok):
                self.assertEqual(self._check(self.text.replace(row, row[:-3] + f"{ok} |")), [])
        problems = self._check(self.text.replace(row, row[:-3] + "保留 |"))
        self.assertEqual(problems, [f"{TC}: {COMPARE}: REQ-136: 判定が未・よい・直すのどれでもない"])

    def test_tc082_swapped_req_fails(self):
        a, b = self._row("REQ-134"), self._row("REQ-138")
        text = self.text.replace(a, a.replace("REQ-134", "REQ-138")).replace(b, b.replace("REQ-138", "REQ-134"))
        problems = self._check(text)
        self.assertEqual(sorted(problems), sorted([
            f"{TC}: {COMPARE}: REQ-138: 観点と REQ が合わない", f"{TC}: {COMPARE}: REQ-134: 観点と REQ が合わない"]))

    def test_tc082_unknown_and_later_reqs(self):
        row = self._row("REQ-139")
        self.assertEqual(self._check(self.text.replace(row, row + "\n" + row.replace("REQ-139", "REQ-199"))),
                         [f"{TC}: {COMPARE}: 知らない REQ の行がある"])
        later = self._row("REQ-141")
        self.assertEqual(self._check(self.text.replace(later + "\n", "")), [])  # 必ず持つのは 6 観点のまま
        self.assertEqual(self._check(self.text.replace(later, later + "\n" + later)),
                         [f"{TC}: {COMPARE}: REQ-141: 行が重なっている"])
        not_here = row.replace("REQ-139", "REQ-140").replace("Developer が採用用途として成立するか",
                                                             "PC・スマートフォン双方で見やすいか")
        self.assertEqual(self._check(self.text.replace(row, row + "\n" + not_here)),
                         [f"{TC}: {COMPARE}: 知らない REQ の行がある"])

    def test_tc082_changed_header_or_missing_section_fails(self):
        problems = self._check(self.text.replace("| 判定 |", "| 結果 |"))
        self.assertEqual(problems, [f"{TC}: {COMPARE}: 観点の表の見出しが決まった列でない"])
        problems = self._check(self.text.replace("### 観点", "### 見方"))
        self.assertEqual(problems, [f"{TC}: {COMPARE}: 観点の小節がちょうど 1 つでない"])
        problems = self._check(self.text.replace("## M2 のデザインレビュー", "## 別の節"))
        self.assertEqual(problems, [f"{TC}: {COMPARE}: M2 のデザインレビューの節がちょうど 1 つでない"])

    def test_tc082_developer_row_needs_pre_publish_check(self):
        row = self._row("REQ-139")
        problems = self._check(self.text.replace(row, row.replace("公開前検証", "検証")))
        self.assertEqual(problems, [f"{TC}: {COMPARE}: REQ-139: 見る画面に公開前検証がない"])

    def test_tc082_screen_png_must_exist(self):
        row = self._row("REQ-134")
        text = self.text.replace(row, row.replace("| Overview |", "| Overview `shots/real-overview-pc.png` |"))
        self.assertEqual(self._check(text), [f"{TC}: {COMPARE}: REQ-134: 見る画面の PNG が実在しない"])
        shot = self.repo / ".ai/design/shots/real-overview-pc.png"
        shot.parent.mkdir(parents=True)
        shot.write_bytes(FAKE_PNG)
        self.assertEqual(self._check(text), [])

    def test_tc082_keeps_tc061_passing(self):
        self.assertEqual(check_design.check_compare(ROOT), [])
        (self.repo / COMPARE).write_text(pending(self.text), encoding="utf-8")
        self.assertEqual(check_design.check_compare(self.repo), [])

    def test_tc082_cli_exit_values(self):
        self.assertEqual(run_cli("--repo", str(ROOT)), (0, "", ""))
        row = self._row("REQ-135")
        (self.repo / COMPARE).write_text(self.text.replace(row + "\n", ""), encoding="utf-8")
        code, out, err = run_cli("--repo", str(self.repo))
        self.assertEqual((code, out), (1, ""))
        self.assertIn(f"{TC}: {COMPARE}: REQ-135: 行が欠けている", err)


if __name__ == "__main__":
    unittest.main()
