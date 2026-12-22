import ast
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, FAKE_LIST, ROOT, SCHEMA, dump, load, run_verify, temp_content

FORBIDDEN = {
    "socket", "ssl", "http", "urllib", "urllib3", "ftplib", "smtplib", "poplib", "imaplib", "telnetlib",
    "xmlrpc", "socketserver", "asyncio", "requests", "sqlite3", "dbm", "shelve", "importlib", "subprocess",
}


def imported_modules(source):
    """ソースが import する最上位のモジュール名の集合。"""
    found = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            found.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            found.add(node.module.split(".")[0])
        elif isinstance(node, ast.Call) and getattr(node.func, "id", "") in ("__import__", "exec", "eval"):
            found.add("__import__")
    return found


def _stdlib_prefixes():
    """動いている処理系自身の前置きと、その記号リンクを辿った実体の道（標準ライブラリの置き場）。"""
    found = []
    for p in (sys.prefix, sys.base_prefix, sys.exec_prefix):
        for q in (p, os.path.realpath(p)):
            if q not in found:
                found.append(q)
    return tuple(found)


STDLIB_PREFIXES = _stdlib_prefixes()

AUDIT_RUNNER = """
import sys
events = []
def hook(event, args):
    if event == "open" and isinstance(args[0], (str, bytes, int)) and not isinstance(args[0], int):
        events.append(("open", args[0] if isinstance(args[0], str) else args[0].decode()))
    elif event.startswith("socket."):
        events.append((event, ""))
sys.addaudithook(hook)
from tools.verify.__main__ import main
code = main(sys.argv[1:])
for kind, path in events:
    print(kind, path, file=sys.stdout)
sys.exit(code)
"""


AUDIT_BUILD_RUNNER = AUDIT_RUNNER.replace(
    "from tools.verify.__main__ import main", "from tools.build.__main__ import main")


class Tc007ToolsBoundary(unittest.TestCase):
    def test_tc007_build_opens_only_content_templates_assets(self):
        """ページの生成（tools.build）が開くのは、一時の content・templates/・assets/・出力先・自分のコード・標準ライブラリだけで、
        ネットワークを使わない。"""
        tmp, cleanup = temp_content()
        self.addCleanup(cleanup)
        out_root = Path(tempfile.mkdtemp(prefix="ps073-"))
        self.addCleanup(lambda: shutil.rmtree(out_root, ignore_errors=True))
        out = out_root / "dist"
        p = subprocess.run(
            [sys.executable, "-c", AUDIT_BUILD_RUNNER, str(tmp), str(out)],
            cwd=ROOT, capture_output=True, text=True,
            env={"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"},
        )
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue((out / "index.html").is_file())
        allowed = [str(tmp.resolve()), str(tmp), str(ROOT / "templates"), str(ROOT / "assets"),
                   str(out_root.resolve()), str(out_root)]
        opened = [l.split(" ", 1)[1] for l in p.stdout.splitlines() if l.startswith("open ")]
        self.assertTrue(opened)
        self.assertTrue(any(o.startswith(str(ROOT / "templates")) for o in opened))
        for path in opened:
            full = path if os.path.isabs(path) else str(ROOT / path)
            if full.startswith(str(ROOT / "tools")) or full.startswith(str(ROOT / "tests")):
                continue  # 自分のコードの読み込み（import）
            if any(full.startswith(a) for a in allowed):
                continue
            if full.startswith(STDLIB_PREFIXES):
                continue  # 標準ライブラリの読み込み
            self.fail(f"想定外の場所を開いた: {full}")
        self.assertFalse([l for l in p.stdout.splitlines() if l.startswith("socket.")])

    def test_tc007_build_imports_only_allowed_standard_modules(self):
        allowed = {"json", "html", "string", "re", "pathlib", "shutil", "sys", "tools"}
        for f in sorted((ROOT / "tools" / "build").glob("*.py")):
            self.assertLessEqual(imported_modules(f.read_text(encoding="utf-8")), allowed, f.name)

    def test_tc007_import_scanner_detects_socket(self):
        self.assertIn("socket", imported_modules("import socket"))
        self.assertIn("urllib", imported_modules("from urllib.request import urlopen"))

    def test_tc007_tools_import_no_network_or_db_libraries(self):
        files = sorted((ROOT / "tools").rglob("*.py"))
        self.assertTrue(files)
        for f in files:
            bad = imported_modules(f.read_text(encoding="utf-8")) & (FORBIDDEN | {"__import__"})
            self.assertEqual(bad, set(), str(f.relative_to(ROOT)))

    def test_tc007_repo_scan_is_exempt_only_as_verify_script_entry(self):
        """S-16 の repo_scan はレポジトリ全体を読む除外。ほかの tools/ のコードから import されない。"""
        scan = ROOT / "tools" / "verify" / "repo_scan.py"
        self.assertTrue(scan.is_file())
        for f in sorted((ROOT / "tools").rglob("*.py")):
            if f == scan:
                continue
            self.assertNotIn("repo_scan", f.read_text(encoding="utf-8"), str(f.relative_to(ROOT)))

    def test_tc007_entry_opens_only_content_and_schema(self):
        tmp, cleanup = temp_content()
        self.addCleanup(cleanup)
        p = subprocess.run(
            [sys.executable, "-c", AUDIT_RUNNER, str(tmp)],
            cwd=ROOT, capture_output=True, text=True,
            env={"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin", "DENY_LIST_FILE": str(FAKE_LIST)},
        )
        self.assertEqual(p.returncode, 0, p.stderr)
        allowed = [str(tmp.resolve()), str(tmp), str(SCHEMA.resolve())]
        opened = [l.split(" ", 1)[1] for l in p.stdout.splitlines() if l.startswith("open ")]
        self.assertTrue(opened)
        for path in opened:
            full = path if os.path.isabs(path) else str(ROOT / path)
            if full.startswith(str(ROOT / "tools")) or full.startswith(str(ROOT / "tests")):
                continue  # 自分のコードの読み込み（import）
            if any(full.startswith(a) for a in allowed):
                continue
            if full.startswith(STDLIB_PREFIXES):
                continue  # 標準ライブラリの読み込み
            self.fail(f"想定外の場所を開いた: {full}")
        self.assertFalse([l for l in p.stdout.splitlines() if l.startswith("socket.")])


class Tc007TextPathRefusals(unittest.TestCase):
    def setUp(self):
        self.dir, cleanup = temp_content()
        self.addCleanup(cleanup)

    def _set_concept(self, value):
        p = self.dir / "overview.json"
        v = load(p)
        v["concept_text"] = value
        dump(p, v)

    def test_tc007_paths_outside_text_are_refused(self):
        for bad in ("../outside.md", "/tmp/fake-outside.md", "https://example.invalid/fake.md"):
            with self.subTest(bad=bad):
                self._set_concept(bad)
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertIn("overview.json: $.concept_text: スキーマ", err)
                self.assertNotIn(bad, err)

    def test_tc007_check_text_paths_refuses_without_schema_pattern(self):
        from tools.verify import refs
        for bad in ("../outside.md", "text/../../outside.md", "/tmp/fake-outside.md",
                    "https://example.invalid/fake.md", "text\\fake.md", "", None, 5, "other/fake.md"):
            with self.subTest(bad=bad):
                lines = refs.check_text_paths(self.dir, {"overview": {"concept_text": bad}})
                self.assertEqual(len(lines), 1)
        ok = refs.check_text_paths(self.dir, {"overview": load(self.dir / "overview.json")})
        self.assertEqual(ok, [])

    def test_tc007_symlink_to_outside_is_refused(self):
        outside = self.dir.parent / "fake-outside.md"
        outside.write_text("fake", encoding="utf-8")
        link = self.dir / "text" / "fake-link.md"
        try:
            link.symlink_to(outside)
        except (OSError, NotImplementedError):
            self.skipTest("記号リンクを作れない環境")
        self._set_concept("text/fake-link.md")
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertIn("overview.json: $.concept_text: スキーマ", err)

    def test_tc007_missing_directory_and_non_utf8_text_are_refused(self):
        (self.dir / "text" / "fake-dir.md").mkdir()
        (self.dir / "text" / "fake-bin.md").write_bytes(b"\xff\xfe\x00")
        for name in ("text/fake-missing.md", "text/fake-dir.md", "text/fake-bin.md"):
            with self.subTest(name=name):
                self._set_concept(name)
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertIn("overview.json: $.concept_text: スキーマ", err)


if __name__ == "__main__":
    unittest.main()
