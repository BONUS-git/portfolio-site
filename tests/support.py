"""テストの共通の部品（標準ライブラリだけ）。"""
import json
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


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def dump(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
