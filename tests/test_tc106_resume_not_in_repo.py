"""TC-106: 職務経歴書の名前のファイルをレポジトリに置かない点検 S-27（R-075。scripts/checks/no-personal-docs.sh）。
偽の中身は文字列をつないで組み立てる。"""
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT
from tools.verify.personal_docs import is_excluded, is_resume_name

BODY = "FAKE-" + "CAREER-BODY-1234"
NAMES = ["resume.txt", "docs/My_CV.md", "career-history.txt", "職務経歴書.txt", "profile.pdf", "a.doc", "b.DOCX",
         "resume/notes.txt"]


def run(path=None):
    cmd = ["sh", "scripts/checks/no-personal-docs.sh"] + ([str(path)] if path is not None else [])
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True,
                       env={"PATH": os.environ.get("PATH", "/usr/bin:/bin")})
    return p.returncode, p.stderr


class Tc106ResumeNotInRepo(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.repo = self.tmp / "r"
        self.repo.mkdir()
        self.env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "HOME": str(self.tmp),
                    "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
        self.git("init", "-q")
        self.write("README.md", "架空のレポジトリ\n")

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.repo), *args], check=True, capture_output=True, env=self.env)

    def write(self, rel, data=BODY):
        p = self.repo / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(data, encoding="utf-8")
        return p

    def test_tc106_real_repo_passes(self):
        self.assertEqual(run(), (0, ""))

    def test_tc106_temp_repo_passes(self):
        self.write(".ai/tickets/PS-999-resume-fake.md")
        self.write(".ai/reviews/0999-resume-fake.md")
        self.write(".ai/adr/0999-resume-fake.md")
        self.write("tests/test_tc999_resume_fake.py")
        self.assertEqual(run(self.repo), (0, ""))

    def test_tc106_each_name_fails_without_content(self):
        for tracked in (True, False):
            for name in NAMES:
                with self.subTest(name=name, tracked=tracked):
                    p = self.write(name)
                    if tracked:
                        self.git("add", "-f", "--", name)
                    code, err = run(self.repo)
                    self.assertEqual(code, 1)
                    self.assertIn("S-27: %s: 職務経歴書の名前" % name, err)
                    self.assertNotIn(BODY, err)
                    if tracked:
                        self.git("rm", "-q", "-f", "--", name)
                    else:
                        p.unlink()
                    if p.parent != self.repo:
                        try:
                            p.parent.rmdir()
                        except OSError:
                            pass
        self.assertEqual(run(self.repo), (0, ""))

    def test_tc106_ignored_file_not_counted(self):
        self.write(".gitignore", "private/\n")
        self.write("private/resume.pdf")
        self.assertEqual(run(self.repo), (0, ""))

    def test_tc106_exclusion_is_exact(self):
        for name in (".ai/tickets/resume.md", ".ai/tickets/PS-999-resume.pdf", "tests/resume_helper.py"):
            with self.subTest(name=name):
                p = self.write(name)
                code, err = run(self.repo)
                self.assertEqual(code, 1)
                self.assertIn("S-27: %s: 職務経歴書の名前" % name, err)
                p.unlink()

    def test_tc106_module_rule_units(self):
        for name in ("resume.txt", "A/RESUME/x.md", "My_CV.md", "Career.txt", "職務経歴書.md", "x.PDF", "a.doc", "b.docx"):
            self.assertTrue(is_resume_name(name), name)
        for name in ("style.css", "background.jpg", "README.md", "assets/a.png"):
            self.assertFalse(is_resume_name(name), name)
        self.assertTrue(is_excluded(".ai/tickets/PS-207-r075-resume-not-in-repo-check.md"))
        self.assertTrue(is_excluded(".ai/reviews/0022-m2-security-review.md"))
        self.assertTrue(is_excluded(".ai/adr/0001-fake.md"))
        self.assertTrue(is_excluded("tests/test_tc081_resume_separate.py"))
        self.assertFalse(is_excluded(".ai/tickets/resume.md"))
        self.assertFalse(is_excluded("x/.ai/tickets/PS-999-a.md"))

    def test_tc106_module_usage_errors(self):
        empty = self.tmp / "empty.lst"
        empty.write_bytes(b"")
        for args in ([], [str(self.tmp / "none")], [str(empty)]):
            with self.subTest(args=args):
                p = subprocess.run(["python3", "-m", "tools.verify.personal_docs", *args], cwd=ROOT,
                                   capture_output=True, text=True,
                                   env={"PATH": os.environ.get("PATH", "/usr/bin:/bin"),
                                        "PYTHONDONTWRITEBYTECODE": "1"})
                self.assertEqual(p.returncode, 2)
                self.assertNotIn("resume", p.stderr)


if __name__ == "__main__":
    unittest.main()
