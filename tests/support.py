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


def run_verify(content_dir, extra_args=None):
    """入口 tools.verify を子のプロセスで動かす。(終了の値, 標準エラー) を返す。"""
    args = [str(content_dir)] if content_dir is not None else []
    p = subprocess.run(
        [sys.executable, "-m", "tools.verify", *args, *(extra_args or [])],
        cwd=ROOT, capture_output=True, text=True, env={"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"},
    )
    return p.returncode, p.stderr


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
