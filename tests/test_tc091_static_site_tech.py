"""TC-091: 静的サイトの技術は ADR 0021（採用）で、外の依存のマニフェスト・フレームワークの設定・ほかのビルドの入口がない。
点検の関数 `check(root)` が、行 `TC-091: <相対パス>: <項目>` の一覧を返す。"""
import fnmatch
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT

ADR = ".ai/adr/0021-static-site-python-3-14-check-build-content.md"
MANIFESTS = (
    "package.json", "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "requirements*.txt", "pyproject.toml",
    "Pipfile", "Pipfile.lock", "poetry.lock", "setup.py", "setup.cfg", "Gemfile", "go.mod", "Cargo.toml", "composer.json",
)
FRAMEWORK_CONFIGS = (  # [assumed]
    "next.config.*", "vite.config.*", "astro.config.*", "nuxt.config.*", "svelte.config.*", "gatsby-config.*",
    "webpack.config.*", "tsconfig.json", ".eleventy.js",
)
BUILD_ENTRIES = ("Makefile", "justfile", "Taskfile.yml")
SKIP_DIRS = {".git", "test-results", "__pycache__", ".venv", "venv", "node_modules", "dist", "build", "coverage"}  # [assumed]


def _row(rel, item):
    return f"TC-091: {rel}: {item}"


def _files(root):
    """点検するファイルの相対パス。git の木なら、追跡中と無視されていない未追跡のファイル（S-16 と同じ）。
    git の木でなければ、SKIP_DIRS を除いて歩く。"""
    try:
        res = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            capture_output=True, check=True,
        )
        top = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "--show-toplevel"], capture_output=True, check=True, text=True,
        ).stdout.strip()
        if Path(top).resolve() == Path(root).resolve():
            return [r for r in res.stdout.decode("utf-8").split("\0") if r and (Path(root) / r).is_file()]
    except (OSError, subprocess.CalledProcessError):
        pass
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        out.extend((Path(dirpath) / f).relative_to(root).as_posix() for f in filenames)
    return out


def _code_lines(path):
    return [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if not ln.strip().startswith("#")]


def check(root):
    root = Path(root)
    out = []
    adr = root / ADR
    if not adr.is_file() or "- 状態: 採用" not in adr.read_text(encoding="utf-8").splitlines():
        out.append(_row(ADR, "採用でない"))
    for rel in _files(root):
        f = rel.rsplit("/", 1)[-1]
        if any(fnmatch.fnmatchcase(f, pat) for pat in MANIFESTS):
            out.append(_row(rel, "外の依存のマニフェスト"))
        if any(fnmatch.fnmatchcase(f, pat) for pat in FRAMEWORK_CONFIGS):
            out.append(_row(rel, "フレームワークの設定"))
    scripts = root / "scripts"
    if scripts.is_dir():
        for p in sorted(scripts.glob("build*")):
            if p.name not in ("build-site.sh", "build.sh"):
                out.append(_row(p.relative_to(root).as_posix(), "ほかのビルドの入口"))
    for name in BUILD_ENTRIES:
        if (root / name).exists():
            out.append(_row(name, "ほかのビルドの入口"))
    build = root / "scripts" / "build.sh"
    if not build.is_file() or not any("sh scripts/build-site.sh" in ln for ln in _code_lines(build)):
        out.append(_row("scripts/build.sh", "build-site.sh を動かさない"))
    wf = root / ".github" / "workflows"
    texts = [p.read_text(encoding="utf-8") for p in sorted(wf.glob("*.yml"))] if wf.is_dir() else []
    if not any("sh scripts/build.sh" in t for t in texts):
        out.append(_row(".github/workflows", "build.sh を動かさない"))
    return sorted(out)


class Tc091StaticSiteTech(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for rel in (ADR, "scripts/build-site.sh", "scripts/build.sh", ".github/workflows/check.yml"):
            dst = self.root / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / rel, dst)

    def _touch(self, rel, text="FAKE\n"):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def test_tc091_real_repository_passes(self):
        self.assertEqual(check(ROOT), [])

    def test_tc091_copy_of_the_tree_passes(self):
        self.assertEqual(check(self.root), [])

    def test_tc091_each_change_returns_one_line(self):
        for rel, item in (
            ("package.json", "外の依存のマニフェスト"),
            ("requirements.txt", "外の依存のマニフェスト"),
            ("next.config.js", "フレームワークの設定"),
            ("scripts/build-next.sh", "ほかのビルドの入口"),
            ("Makefile", "ほかのビルドの入口"),
        ):
            with self.subTest(rel=rel):
                self._touch(rel)
                self.assertEqual(check(self.root), [_row(rel, item)])
                (self.root / rel).unlink()

    def test_tc091_ignored_dirs_are_not_scanned(self):
        for rel in (".venv/lib/pyproject.toml", ".venv/setup.cfg", "node_modules/x/package.json"):
            self._touch(rel)
        self.assertEqual(check(self.root), [])

    def test_tc091_adr_not_adopted_fails(self):
        p = self.root / ADR
        p.write_text(p.read_text(encoding="utf-8").replace("- 状態: 採用", "- 状態: 提案"), encoding="utf-8")
        self.assertEqual(check(self.root), [_row(ADR, "採用でない")])

    def test_tc091_build_without_build_site_fails(self):
        p = self.root / "scripts" / "build.sh"
        lines = [ln for ln in p.read_text(encoding="utf-8").splitlines() if not re.search(r"^\s*DENY_LIST_FILE=.*sh scripts/build-site\.sh", ln)]
        p.write_text("\n".join(lines) + "\n", encoding="utf-8")
        self.assertEqual(check(self.root), [_row("scripts/build.sh", "build-site.sh を動かさない")])

    def test_tc091_workflow_without_build_fails(self):
        p = self.root / ".github" / "workflows" / "check.yml"
        p.write_text(p.read_text(encoding="utf-8").replace("sh scripts/build.sh", "true"), encoding="utf-8")
        self.assertEqual(check(self.root), [_row(".github/workflows", "build.sh を動かさない")])


if __name__ == "__main__":
    unittest.main()
