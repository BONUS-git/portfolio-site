import os
import subprocess
import sys
import tempfile
import unittest

from tests.support import ROOT, TempRepo

# 偽の値は文字列をつないで組み立てる（S-16 の点検がこのファイル自身に当たらないように）。`FAKE-` で始まらない形
FAKE_TOKEN_VALUE = "ghp" + "_" + "Abcd1234Efgh5678"
FAKE_ASSIGN_VALUE = "hunter" + "2" + "zzzz"
FAKE_ASSIGN = "pass" + "word" + " = " + FAKE_ASSIGN_VALUE


class Tc046RepoWideCredentials(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo()
        self.addCleanup(self.repo.cleanup)

    def test_tc046_clean_repo_passes(self):
        self.repo.write("docs/note.md", "ふつうの文書。架空の経歴。\n")
        rc, err = self.repo.check()
        self.assertEqual(rc, 0, err)

    def test_tc046_tracked_and_untracked_credentials_fail(self):
        self.repo.write(".ai/tracked.md", "鍵: " + FAKE_TOKEN_VALUE + "\n")
        self.repo.git("add", ".ai/tracked.md")
        self.repo.write("docs/untracked.md", FAKE_ASSIGN + "\n")
        rc, err = self.repo.check()
        self.assertNotEqual(rc, 0)
        self.assertIn("S-16: .ai/tracked.md: C1", err)
        self.assertIn("S-16: docs/untracked.md: C1", err)

    def test_tc046_failure_output_has_names_only_no_values(self):
        self.repo.write("docs/a.md", "x " + FAKE_TOKEN_VALUE + "\n" + FAKE_ASSIGN + "\n")
        rc, err = self.repo.check()
        self.assertNotEqual(rc, 0)
        self.assertIn("S-16: docs/a.md: C1", err)
        for value in (FAKE_TOKEN_VALUE, FAKE_ASSIGN_VALUE, "Abcd1234"):
            self.assertNotIn(value, err)

    def test_tc046_git_ignored_files_are_not_scanned(self):
        self.repo.write("debug.log", FAKE_TOKEN_VALUE + "\n")  # .gitignore の `*.log`
        rc, err = self.repo.check()
        self.assertEqual(rc, 0, err)

    def test_tc046_empty_file_list_fails(self):
        with tempfile.TemporaryDirectory() as d:
            lst = os.path.join(d, "list")
            open(lst, "wb").close()
            p = subprocess.run([sys.executable, "-m", "tools.verify.repo_scan", lst], cwd=ROOT,
                               capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})
        self.assertEqual(p.returncode, 2)


if __name__ == "__main__":
    unittest.main()
