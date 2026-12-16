"""BONUS 側の手順の文書 docs/bonus-update.md の点検（TC-038）。本物の文書を一時の場所に写して壊す。"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT

DOC = ROOT / "docs" / "bonus-update.md"
HEADINGS = ("## 置き場", "## 形", "## 検査の動かし方", "## 作業の枝と取り込みの依頼")
WORDS = ("DENY_LIST_FILE", "sh scripts/check.sh", "bonus/update-<YYYYMMDD-HHMM>", "content/updates.json")


def run_check(path):
    p = subprocess.run([sys.executable, "-m", "tests.check_bonus_doc", str(path)], cwd=ROOT,
                       capture_output=True, text=True, env={"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"})
    return p.returncode, p.stdout, p.stderr


class Tc038BonusUpdateDoc(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.text = DOC.read_text(encoding="utf-8")

    def _write(self, text):
        p = self.tmp / "bonus-update.md"
        p.write_text(text, encoding="utf-8")
        return p

    def test_tc038_real_doc_passes_with_no_output(self):
        self.assertEqual(run_check(DOC), (0, "", ""))

    def test_tc038_removing_a_heading_fails(self):
        for h in HEADINGS:
            with self.subTest(heading=h):
                self.assertIn(h + "\n", self.text)
                code, out, err = run_check(self._write(self.text.replace(h + "\n", "")))
                self.assertEqual(code, 1)
                self.assertIn(f": {h}: 節がない", err)

    def test_tc038_removing_a_required_word_fails(self):
        for w in WORDS:
            with self.subTest(word=w):
                self.assertIn(w, self.text)
                code, out, err = run_check(self._write(self.text.replace(w, "")))
                self.assertEqual(code, 1)
                self.assertIn(f"{w} がない", err)

    def test_tc038_duplicate_heading_fails(self):
        code, out, err = run_check(self._write(self.text + "\n## 置き場\n\n二つ目。\n"))
        self.assertEqual(code, 1)
        self.assertIn(": ## 置き場: 節がない", err)

    def test_tc038_fake_secrets_fail_with_item_only(self):
        cases = {
            "C4": "内部の " + "build-box" + "." + "internal" + " に接続する。",
            "C1": "鍵 " + "AKIA" + "FAKE" * 4 + " を使う。",
            "C4 ": "置き場は " + "/" + "Users" + "/" + "fakeuser" + " の下。",
            "URL": "参照 " + "https" + "://" + "example.invalid" + " を見る。",
        }
        for item, line in cases.items():
            with self.subTest(item=item):
                code, out, err = run_check(self._write(self.text + "\n" + line + "\n"))
                self.assertEqual(code, 1)
                self.assertIn(f": {item.strip()}", err)
                for secret in line.split():
                    if len(secret) > 8 and secret.isascii():
                        self.assertNotIn(secret, err)
                        self.assertNotIn(secret, out)

    def test_tc038_repo_scan_sees_the_doc(self):
        # レポジトリ全体の点検 S-16（TC-046・TC-047）が文書を見て、通る
        lst = self.tmp / "list"
        lst.write_bytes(b"docs/bonus-update.md\0")
        p = subprocess.run([sys.executable, "-m", "tools.verify.repo_scan", str(lst)], cwd=ROOT,
                           capture_output=True, text=True, env={"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"})
        self.assertEqual((p.returncode, p.stderr), (0, ""))

    def test_tc038_unreadable_doc_exits_2(self):
        code, out, err = run_check(self.tmp / "missing.md")
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
