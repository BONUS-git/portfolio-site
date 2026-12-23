"""TC-061: compare.md に全ページ × 2 つの幅の行があり、各行が決まった形のスクリーンショットを指す
（「撮った」が 未（G-059） の行も通す。12 枚の実在は TC-039）。
本物を一時の場所に写し、「撮った」を未に戻して壊す。偽の PNG だけを使う。"""
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests import check_design
from tests.support import ROOT

COMPARE = ".ai/design/compare.md"
MOCK = ".ai/design/mock/ac-timeline"
FAKE_PNG = b"\x89PNG\r\n\x1a\n" + b"fake"


_DONE_CELL = re.compile(r"(\| shots/[a-z]+-(?:pc|sp)\.png \| )済み( \|)")


def pending(text):
    """compare.md の本文の「撮った」の列だけを 未（G-059） に戻す（一時のレポジトリで未の形を作る）。"""
    return _DONE_CELL.sub(r"\1未（G-059）\2", text)


def run_cli(*args):
    p = subprocess.run([sys.executable, "-m", "tests.check_design", *args], cwd=ROOT, capture_output=True, text=True,
                       env={"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"})
    return p.returncode, p.stdout, p.stderr


class Tc061CompareShape(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        shutil.copytree(ROOT / MOCK, self.repo / MOCK)
        shutil.copy(ROOT / ".ai/design/notes.md", self.repo / ".ai/design/notes.md")
        self.text = pending((ROOT / COMPARE).read_text(encoding="utf-8"))
        (self.repo / COMPARE).write_text(self.text, encoding="utf-8")
        self.rows = [x for x in self.text.splitlines() if x.startswith("| ") and "| 未（G-059）" in x]

    def _check(self, text):
        (self.repo / COMPARE).write_text(text, encoding="utf-8")
        return check_design.check_compare(self.repo)

    def _row(self, page, width):
        return next(r for r in self.rows if r.startswith(f"| {page} | {width} |"))

    def test_tc061_real_compare_passes(self):
        self.assertEqual(len(self.rows), 12)
        self.assertEqual(check_design.check_compare(self.repo), [])
        self.assertEqual(check_design.check_compare(ROOT), [])

    def test_tc061_missing_row_fails(self):
        problems = self._check(self.text.replace(self._row("Metrics", "PC") + "\n", ""))
        self.assertEqual(problems, [f"TC-061: {COMPARE}: Metrics・PC: 行が欠けている"])

    def test_tc061_duplicate_row_fails(self):
        row = self._row("Developer", "スマートフォン")
        problems = self._check(self.text.replace(row + "\n", row + "\n" + row + "\n"))
        self.assertEqual(problems, [f"TC-061: {COMPARE}: Developer・スマートフォン: 行が重なっている"])

    def test_tc061_unknown_page_or_width_fails(self):
        row = self._row("Overview", "PC")
        for bad in (row.replace("| Overview |", "| Contact |"), row.replace("| PC |", "| タブレット |")):
            with self.subTest(row=bad[:20]):
                problems = self._check(self.text.replace(row, bad))
                self.assertIn(f"TC-061: {COMPARE}: 知らないページか幅の行がある", problems)

    def test_tc061_wrong_shot_name_fails(self):
        row = self._row("Architecture", "PC")
        problems = self._check(self.text.replace(row, row.replace("architecture-pc.png", "architecture-wide.png")))
        self.assertEqual(problems, [f"TC-061: {COMPARE}: Architecture・PC: スクリーンショットの名前が違う"])

    def test_tc061_missing_mock_fails(self):
        (self.repo / MOCK / "updates.html").unlink()
        problems = check_design.check_compare(self.repo)
        self.assertEqual(sorted(problems), sorted(
            f"TC-061: {COMPARE}: 更新履歴・{w}: モックのパスが違うか実在しない" for w in ("PC", "スマートフォン")))

    def test_tc061_unknown_taken_value_fails(self):
        row = self._row("Metrics", "スマートフォン")
        problems = self._check(self.text.replace(row, row.replace("未（G-059）", "撮影中")))
        self.assertEqual(problems, [f"TC-061: {COMPARE}: Metrics・スマートフォン: 「撮った」の値が違う"])

    def test_tc061_changed_header_fails(self):
        problems = self._check(self.text.replace("| 撮った |", "| 撮影 |"))
        self.assertEqual(problems, [f"TC-061: {COMPARE}: 表の見出しが決まった列でない"])

    def test_tc061_done_without_file_fails(self):
        row = self._row("Overview", "PC")
        problems = self._check(self.text.replace(row, row.replace("未（G-059）", "済み")))
        self.assertEqual(problems, [f"TC-061: {COMPARE}: Overview・PC: スクリーンショットが実在しない"])

    def test_tc061_done_with_non_png_fails_and_fake_png_passes(self):
        row = self._row("Overview", "PC")
        text = self.text.replace(row, row.replace("未（G-059）", "済み"))
        shot = self.repo / ".ai/design/shots/overview-pc.png"
        shot.parent.mkdir(parents=True)
        shot.write_bytes(b"not a png")
        self.assertEqual(self._check(text), [f"TC-061: {COMPARE}: Overview・PC: スクリーンショットが PNG でない"])
        shot.write_bytes(FAKE_PNG)
        self.assertEqual(self._check(text), [])

    def test_tc061_cli_exit_values(self):
        self.assertEqual(run_cli("--repo", str(ROOT)), (0, "", ""))
        row = self._row("Overview", "PC")
        (self.repo / COMPARE).write_text(self.text.replace(row + "\n", ""), encoding="utf-8")
        code, out, err = run_cli("--repo", str(self.repo))
        self.assertEqual((code, out), (1, ""))
        self.assertIn("TC-061: .ai/design/compare.md: Overview・PC: 行が欠けている", err)
        self.assertEqual(run_cli("--repo", str(self.repo / "missing"))[0], 2)
        self.assertEqual(run_cli()[0], 2)


if __name__ == "__main__":
    unittest.main()
