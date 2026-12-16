"""テストの共通の部品（標準ライブラリだけ）。"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
SCHEMA = ROOT / "schema"
SECTIONS = ("overview", "development", "metrics", "architecture", "developer", "updates")


FAKE_LIST = ROOT / "tests" / "fixtures" / "deny-list.fake.txt"


def run_verify_env(content_dir, env, extra_args=None):
    """env をそのまま渡して入口を動かす。(終了の値, 標準エラー) を返す。"""
    args = [str(content_dir)] if content_dir is not None else []
    p = subprocess.run(
        [sys.executable, "-m", "tools.verify", *args, *(extra_args or [])],
        cwd=ROOT, capture_output=True, text=True, env=env,
    )
    return p.returncode, p.stderr


def run_verify(content_dir, extra_args=None, deny_list=FAKE_LIST):
    """入口 tools.verify を子のプロセスで動かす。既定では偽の一覧を渡す。(終了の値, 標準エラー) を返す。"""
    env = {"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"}
    if deny_list is not None:
        env["DENY_LIST_FILE"] = str(deny_list)
    return run_verify_env(content_dir, env, extra_args)


def temp_content():
    """content/ の一時のコピーを作り、(ディレクトリ, 後始末) を返す。"""
    tmp = Path(tempfile.mkdtemp(prefix="ps068-"))
    dst = tmp / "content"
    shutil.copytree(CONTENT, dst)
    return dst, lambda: shutil.rmtree(tmp, ignore_errors=True)


def _isolated_env(tmp):
    """利用者と OS の git の設定を読まない環境（外のレポジトリの値も引き継がない）。"""
    home = Path(tmp) / "home"
    home.mkdir(exist_ok=True)
    return {
        "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
        "PYTHONDONTWRITEBYTECODE": "1",
        "HOME": str(home),
        "XDG_CONFIG_HOME": str(home / ".config"),
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CEILING_DIRECTORIES": str(tmp),
        "CHECK_SELFTEST": "0",  # 中の check.sh は自分のテストを動かし直さない
    }


class TempRepo:
    """切り離した一時のレポジトリ（scripts/check.sh が通る最小の形）。S-16 のテストが使う。"""

    def __init__(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="ps033-"))
        self.root = self.tmp / "r"
        self.env = _isolated_env(self.tmp)
        r = self.root
        (r / "scripts").mkdir(parents=True)
        (r / ".ai").mkdir()
        (r / "tests" / "fixtures").mkdir(parents=True)
        for name in ("scripts/check.sh", "scripts/check-python-version.sh", ".python-version", ".gitignore"):
            shutil.copy(ROOT / name, r / name)
        for name in ("content", "schema", "tools"):
            shutil.copytree(ROOT / name, r / name, ignore=shutil.ignore_patterns("__pycache__"))
        (r / ".ai" / "brief.md").write_text("brief\n", encoding="utf-8")
        (r / "LICENSE").write_text("license\n", encoding="utf-8")
        shutil.copy(ROOT / "tests" / "fixtures" / "deny-list.fake.txt", r / "tests" / "fixtures" / "deny-list.fake.txt")
        shutil.copy(ROOT / "tests" / "fixtures" / "environment.pass.md", r / ".ai" / "environment.md")
        self.git("-c", "init.defaultBranch=main", "init", "-q")

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.root), *args], check=True, capture_output=True, env=self.env)

    def write(self, rel, data):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(data, str):
            data = data.encode("utf-8")
        p.write_bytes(data)
        return p

    def check(self):
        """sh scripts/check.sh を動かす。(終了の値, 標準エラー) を返す。"""
        p = subprocess.run(["sh", "scripts/check.sh"], cwd=self.root, capture_output=True, text=True, env=self.env)
        return p.returncode, p.stderr

    def cleanup(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def dump(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
