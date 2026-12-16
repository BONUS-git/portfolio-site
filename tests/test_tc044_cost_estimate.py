"""費用の見込みの節の点検（TC-044）。本物の文書を一時の場所に写して壊す。"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT

DOC = ROOT / ".ai" / "deploy" / "readiness.md"
HEADINGS = ("## 費用の見込み", "## 費用の前提")
ROWS = ("ホスティング", "ドメイン", "このレポジトリ側の自動の実行の環境")


def run_check(path):
    p = subprocess.run([sys.executable, "-m", "tests.check_cost_doc", str(path)], cwd=ROOT,
                       capture_output=True, text=True, env={"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"})
    return p.returncode, p.stdout, p.stderr


class Tc044CostEstimate(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.text = DOC.read_text(encoding="utf-8")

    def _write(self, text):
        p = self.tmp / "readiness.md"
        p.write_text(text, encoding="utf-8")
        return p

    def test_tc044_real_doc_passes_with_no_output(self):
        self.assertEqual(run_check(DOC), (0, "", ""))

    def test_tc044_removing_a_heading_fails(self):
        for h in HEADINGS:
            with self.subTest(heading=h):
                self.assertIn(h + "\n", self.text)
                code, out, err = run_check(self._write(self.text.replace(h + "\n", "")))
                self.assertEqual(code, 1)
                self.assertIn(f": {h}: 節がない", err)

    def test_tc044_duplicate_heading_fails(self):
        code, out, err = run_check(self._write(self.text + "\n## 費用の見込み\n\n二つ目。\n"))
        self.assertEqual(code, 1)
        self.assertIn(": ## 費用の見込み: 節がない", err)

    def test_tc044_removing_a_cost_row_fails(self):
        for name in ROWS:
            with self.subTest(row=name):
                lines = [ln for ln in self.text.splitlines(keepends=True)
                         if not (ln.startswith("| " + name) and "円" in ln)]
                self.assertNotEqual("".join(lines), self.text)
                code, out, err = run_check(self._write("".join(lines)))
                self.assertEqual(code, 1)
                self.assertIn(f"{name} の行がない", err)

    def test_tc044_bad_monthly_amount_fails(self):
        out_lines = []
        for ln in self.text.splitlines(keepends=True):
            if ln.startswith("| ホスティング") and "円" in ln:
                ln = ln.replace("| 0 円 |", "| 無料 |", 1)
            out_lines.append(ln)
        code, out, err = run_check(self._write("".join(out_lines)))
        self.assertEqual(code, 1)
        self.assertIn("ホスティング の月額の形", err)

    def test_tc044_empty_premise_cell_fails(self):
        out_lines = []
        for ln in self.text.splitlines(keepends=True):
            if ln.startswith("| ホスティング") and "円" in ln:
                cells = ln.rstrip("\n").strip("|").split("|")
                cells[4] = " "
                ln = "|" + "|".join(cells) + "|\n"
            out_lines.append(ln)
        code, out, err = run_check(self._write("".join(out_lines)))
        self.assertEqual(code, 1)
        self.assertIn("ホスティング の前提がない", err)

    def test_tc044_premise_without_bullets_fails(self):
        head, _, tail = self.text.partition("## 費用の前提")
        tail = "\n".join(ln[2:] if ln.startswith("- ") else ln for ln in tail.splitlines()) + "\n"
        code, out, err = run_check(self._write(head + "## 費用の前提" + tail))
        self.assertEqual(code, 1)
        self.assertIn("箇条がない", err)

    def test_tc044_unreadable_doc_exits_2(self):
        self.assertEqual(run_check(self.tmp / "missing.md")[0], 2)

    def test_tc044_wrong_arguments_exit_2(self):
        p = subprocess.run([sys.executable, "-m", "tests.check_cost_doc"], cwd=ROOT, capture_output=True, text=True,
                           env={"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"})
        self.assertEqual(p.returncode, 2)


if __name__ == "__main__":
    unittest.main()
