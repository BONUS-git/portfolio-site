import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, SAMPLE, FAKE_LIST, ROOT, dump, load, run_verify, run_verify_env, temp_content

BASE_ENV = {"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"}


class Tc011ListFile(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="ps070-"))
        self.addCleanup(lambda: shutil.rmtree(self.tmp, ignore_errors=True))

    def _expect_refused(self, env, reason, secret_parts=()):
        code, err = run_verify_env(CONTENT, env)
        self.assertEqual(code, 2)
        self.assertEqual(err, f"DENY_LIST_FILE: {reason}\n")
        for part in secret_parts:
            self.assertNotIn(part, err)

    def test_tc011_not_passed_exits_2(self):
        self._expect_refused(dict(BASE_ENV), "渡っていない")

    def test_tc011_empty_value_exits_2(self):
        self._expect_refused({**BASE_ENV, "DENY_LIST_FILE": ""}, "渡っていない")

    def test_tc011_missing_path_exits_2(self):
        missing = str(self.tmp / "fake-missing.txt")
        self._expect_refused({**BASE_ENV, "DENY_LIST_FILE": missing}, "読めない", (missing,))

    def test_tc011_directory_exits_2(self):
        d = self.tmp / "fake-dir"
        d.mkdir()
        self._expect_refused({**BASE_ENV, "DENY_LIST_FILE": str(d)}, "読めない", (str(d),))

    def test_tc011_non_utf8_exits_2(self):
        f = self.tmp / "fake-bin.txt"
        f.write_bytes(b"\xff\xfe\x00FAKE-bin\n")
        self._expect_refused({**BASE_ENV, "DENY_LIST_FILE": str(f)}, "読めない", (str(f),))

    def test_tc011_no_counted_lines_exits_2(self):
        f = self.tmp / "fake-empty.txt"
        f.write_text("# コメントだけ\n\n   \n# もう 1 行\n", encoding="utf-8")
        self._expect_refused({**BASE_ENV, "DENY_LIST_FILE": str(f)}, "数える行がない", (str(f), "コメント"))

    def test_tc011_failure_output_does_not_print_list_lines(self):
        word = "FAKE-" + "zz-only-in-list"
        f = self.tmp / "fake-list.txt"
        f.write_text("# メモ\n" + word + "\n", encoding="utf-8")
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        p = d / "overview.json"
        v = load(p)
        v["tagline"] = "前置き " + word + " 後ろ"
        dump(p, v)
        code, err = run_verify(d, deny_list=f)
        self.assertEqual(code, 1)
        self.assertIn("overview.json: $.tagline: C3", err)
        for secret in (word, str(f), "メモ"):
            self.assertNotIn(secret, err)

    def _isolated_check(self, env_list):
        """一時のレポジトリで scripts/check.sh を動かす。git の設定から切り離す（PS-037 と同じ扱い）。"""
        repo = self.tmp / "r"
        shutil.rmtree(repo, ignore_errors=True)
        (repo / "scripts").mkdir(parents=True)
        (repo / ".ai").mkdir()
        (repo / "tests" / "fixtures").mkdir(parents=True)
        for rel in ("scripts/check.sh", "scripts/check-python-version.sh", ".python-version", "LICENSE",
                    ".ai/brief.md", "tests/fixtures/deny-list.fake.txt"):
            shutil.copy(ROOT / rel, repo / rel)
        shutil.copy(ROOT / "tests" / "fixtures" / "environment.pass.md", repo / ".ai" / "environment.md")
        for rel in ("content", "schema", "tools", "templates", "assets"):
            shutil.copytree(ROOT / rel, repo / rel, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copytree(ROOT / "docs", repo / "docs", ignore=shutil.ignore_patterns("__pycache__"))
        for name in ("__init__.py", "check_bonus_doc.py", "check_design.py"):  # S-22 とデザインの点検
            shutil.copy(ROOT / "tests" / name, repo / "tests" / name)
        shutil.copytree(ROOT / ".ai" / "design", repo / ".ai" / "design")
        home =self.tmp / "home"
        home.mkdir(exist_ok=True)
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") and k != "DENY_LIST_FILE"}
        env.update({
            "HOME": str(home), "XDG_CONFIG_HOME": str(home / ".config"),
            "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CEILING_DIRECTORIES": str(self.tmp), "CHECK_SELFTEST": "0", "PYTHONDONTWRITEBYTECODE": "1",
        })
        subprocess.run(["git", "-c", "init.defaultBranch=main", "init", "-q"], cwd=repo, env=env, check=True)
        if env_list is not None:
            env["DENY_LIST_FILE"] = env_list
        return subprocess.run(["sh", "scripts/check.sh"], cwd=repo, env=env, capture_output=True, text=True)

    def test_tc011_check_sh_ignores_outside_value_and_passes_fake_list(self):
        # レポジトリの外の一覧。中身はサンプルにある語（効けば C3 で落ちる）
        outside = self.tmp / "outside-list.txt"
        outside.write_text("システム A\n", encoding="utf-8")
        for name, value in (("なし", None), ("存在しないパス", str(self.tmp / "fake-missing.txt")),
                            ("レポジトリの外の一覧", str(outside))):
            with self.subTest(name=name):
                p = self._isolated_check(value)
                self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
                self.assertIn("check: ok", p.stdout)
        # 対照: 同じ一覧を入口に直接渡すと落ちる
        code, err = run_verify(SAMPLE, deny_list=outside)
        self.assertEqual(code, 1)
        self.assertIn("C3", err)
        self.assertNotIn("システム A", err)


if __name__ == "__main__":
    unittest.main()
