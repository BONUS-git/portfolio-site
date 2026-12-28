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
# 架空のサンプルの固定の木（FR-005）。架空の値・件数・添字はここに当てる
SAMPLE = ROOT / "tests" / "fixtures" / "sample-content"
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
    """架空のサンプルの固定の木（SAMPLE）の一時のコピーを作り、(ディレクトリ, 後始末) を返す。"""
    tmp = Path(tempfile.mkdtemp(prefix="ps068-"))
    dst = tmp / "content"
    shutil.copytree(SAMPLE, dst)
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
        shutil.copytree(SAMPLE, r / "content")
        for name in ("schema", "tools", "templates", "assets"):
            shutil.copytree(ROOT / name, r / name, ignore=shutil.ignore_patterns("__pycache__"))
        (r / ".ai" / "brief.md").write_text("brief\n", encoding="utf-8")
        (r / "LICENSE").write_text("license\n", encoding="utf-8")
        shutil.copytree(ROOT / "docs", r / "docs", ignore=shutil.ignore_patterns("__pycache__"))
        for name in ("__init__.py", "check_bonus_doc.py", "check_design.py"):  # S-22 とデザインの点検
            shutil.copy(ROOT / "tests" / name, r / "tests" / name)
        shutil.copytree(ROOT / "scripts" / "checks", r / "scripts" / "checks")  # scripts/checks/ の点検（S-24）
        shutil.copytree(ROOT / "infra", r / "infra")  # infra/ の点検（S-25）
        shutil.copytree(ROOT / ".ai" / "design", r / ".ai" / "design")  # デザインの点検（TC-001・TC-002・TC-039）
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

    def commit_all(self, message):
        """全部を足して、偽の名前でコミットする（空のコミットも許す）。"""
        self.git("add", "-A")
        self.git("-c", "user.name=Fake Tester", "-c", "user.email=fake@example.invalid",
                 "-c", "commit.gpgsign=false", "commit", "-q", "--allow-empty", "-m", message)

    def check(self):
        """sh scripts/check.sh を動かす。(終了の値, 標準エラー) を返す。"""
        p = subprocess.run(["sh", "scripts/check.sh"], cwd=self.root, capture_output=True, text=True, env=self.env)
        return p.returncode, p.stderr

    def cleanup(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


class PrBaseMixin:
    """S-15 のテストの共通の setUp。main で base をコミットし、作業の枝に移る。"""

    WORK_BRANCH = "bonus/update-20261216-1200"

    def setUp(self):
        self.repo = TempRepo()
        self.addCleanup(self.repo.cleanup)
        self.repo.write("docs/keep.md", "架空の文書。\n")
        self.repo.commit_all("base")
        self.repo.git("checkout", "-q", "-b", self.WORK_BRANCH)

    def touch_content(self):
        p = self.repo.root / "content" / "text" / "overview-concept.md"
        p.write_text(p.read_text(encoding="utf-8") + "\n架空の追記。\n", encoding="utf-8")

    def run_check(self, base="main"):
        """CHECK_PR_BASE=base（None なら渡さない）で check.sh を動かす。"""
        self.repo.env.pop("CHECK_PR_BASE", None)
        if base is not None:
            self.repo.env["CHECK_PR_BASE"] = base
        return self.repo.check()


def _plain_env(deny_list=FAKE_LIST):
    env = {"PYTHONDONTWRITEBYTECODE": "1", "PATH": os.environ.get("PATH", "/usr/bin:/bin")}
    if deny_list is not None:
        env["DENY_LIST_FILE"] = str(deny_list)
    return env


def run_build(content_dir, out_dir, cwd=ROOT):
    """入口 tools.build を子のプロセスで動かす。(終了の値, 標準エラー) を返す。"""
    p = subprocess.run(
        [sys.executable, "-m", "tools.build", str(content_dir), str(out_dir)],
        cwd=cwd, capture_output=True, text=True, env=_plain_env(None),
    )
    return p.returncode, p.stderr


def run_dist(dist_dir, cwd=ROOT):
    """`python3 -m tools.verify --dist <dir>` を動かす。拒否の一覧は渡さない。(終了の値, 標準エラー) を返す。"""
    p = subprocess.run(
        [sys.executable, "-m", "tools.verify", "--dist", str(dist_dir)],
        cwd=cwd, capture_output=True, text=True, env=_plain_env(None),
    )
    return p.returncode, p.stderr


def build_pages(content_dir):
    """content_dir から一時の場所へページを生成し、(出力先, 後始末) を返す。生成が失敗したら AssertionError。"""
    tmp = Path(tempfile.mkdtemp(prefix="ps073-"))
    out = tmp / "dist"
    code, err = run_build(content_dir, out)
    if code != 0:
        shutil.rmtree(tmp, ignore_errors=True)
        raise AssertionError(f"生成が失敗した: {err}")
    return out, lambda: shutil.rmtree(tmp, ignore_errors=True)


class TempBuildTree:
    """scripts/build-site.sh・scripts/build.sh が動く最小の一時のレポジトリ（git なし）。TC-022・TC-050・TC-070 が使う。"""

    def __init__(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="ps073-"))
        self.root = self.tmp / "r"
        r = self.root
        (r / "scripts").mkdir(parents=True)
        (r / "tests" / "fixtures").mkdir(parents=True)
        for name in ("scripts/build-site.sh", "scripts/build.sh", "scripts/check-python-version.sh", ".python-version"):
            shutil.copy(ROOT / name, r / name)
        shutil.copytree(SAMPLE, r / "content")
        for name in ("schema", "tools", "templates", "assets"):
            shutil.copytree(ROOT / name, r / name, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copy(FAKE_LIST, r / "tests" / "fixtures" / "deny-list.fake.txt")
        self.fake_list = r / "tests" / "fixtures" / "deny-list.fake.txt"

    def write(self, rel, data):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data.encode("utf-8") if isinstance(data, str) else data)
        return p

    def build(self, deny_list="default"):
        """sh scripts/build-site.sh を動かす。deny_list が None なら DENY_LIST_FILE を渡さない。(終了の値, 標準エラー) を返す。"""
        if deny_list == "default":
            deny_list = self.fake_list
        p = subprocess.run(["sh", "scripts/build-site.sh"], cwd=self.root, capture_output=True, text=True,
                           env=_plain_env(deny_list))
        return p.returncode, p.stderr

    def check_build(self, env):
        """sh scripts/build.sh を env（明示。外の環境は引き継がない）で動かす。(終了の値, 標準エラー) を返す。"""
        p = subprocess.run(["sh", "scripts/build.sh"], cwd=self.root, capture_output=True, text=True, env=env)
        return p.returncode, p.stderr

    def cleanup(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def dump(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
