"""費用の前提（案 A・BONUS 側の費用を入れない旨・実在の名前がない）の点検（TC-045）。"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT

DOC = ROOT / ".ai" / "deploy" / "readiness.md"
WORDS = ("案 A", "独自ドメインなし", "年 0 円")


def run_check(path):
    p = subprocess.run([sys.executable, "-m", "tests.check_cost_doc", str(path)], cwd=ROOT,
                       capture_output=True, text=True, env={"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"})
    return p.returncode, p.stdout, p.stderr


class Tc045CostPremise(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.text = DOC.read_text(encoding="utf-8")

    def _write(self, text):
        p = self.tmp / "readiness.md"
        p.write_text(text, encoding="utf-8")
        return p

    def _premise_without(self, word):
        head, _, tail = self.text.partition("## 費用の前提")
        self.assertIn(word, tail)
        return head + "## 費用の前提" + tail.replace(word, "")

    def test_tc045_real_doc_passes_with_no_output(self):
        self.assertEqual(run_check(DOC), (0, "", ""))

    def test_tc045_removing_a_premise_word_fails(self):
        for w in WORDS:
            with self.subTest(word=w):
                code, out, err = run_check(self._write(self._premise_without(w)))
                self.assertEqual(code, 1)
                self.assertIn(f"{w} がない", err)

    def test_tc045_missing_bonus_side_line_fails(self):
        lines = [ln for ln in self.text.splitlines(keepends=True) if not ln.startswith("BONUS 側")]
        self.assertNotEqual("".join(lines), self.text)
        code, out, err = run_check(self._write("".join(lines)))
        self.assertEqual(code, 1)
        self.assertIn("BONUS 側の費用を入れない旨の行がない", err)

    def test_tc045_nonzero_domain_fails(self):
        out_lines = []
        for ln in self.text.splitlines(keepends=True):
            if ln.startswith("| ドメイン") and "円" in ln:
                ln = ln.replace("| 0 円 |", "| 150 円 |", 1)
            out_lines.append(ln)
        code, out, err = run_check(self._write("".join(out_lines)))
        self.assertEqual(code, 1)
        self.assertIn("ドメインの月額が 0 円でない", err)

    def test_tc045_real_looking_names_fail_with_item_only(self):
        cases = {
            "C1": "鍵 " + "AKIA" + "FAKE" * 4 + " を使う。",
            "C4": "置き場は " + "/" + "Users" + "/" + "fakeuser" + " の下。",
            "URL": "参照 " + "https" + "://" + "example.invalid" + " を見る。",
            "ドメイン名": "契約 " + "shop" + "." + "example" + "." + "com" + " を使う。",
            "長い数字の列": "アカウント " + "1234" * 3 + " を使う。",
        }
        for item, line in cases.items():
            with self.subTest(item=item):
                code, out, err = run_check(self._write(self.text + "\n" + line + "\n"))
                self.assertEqual(code, 1)
                self.assertIn(f": {item}", err)
                for secret in line.split():
                    if len(secret) > 8 and secret.isascii():
                        self.assertNotIn(secret, err)
                        self.assertNotIn(secret, out)


if __name__ == "__main__":
    unittest.main()
