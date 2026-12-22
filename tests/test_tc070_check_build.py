"""TC-070: scripts/build.sh（ビルドの確かめ。ADR 0012）。偽の一覧で本物の入口を一時の木で動かし、出力を捨てる。
処理系の探し方（PATH → RUNNER_TOOL_CACHE → CI のときだけ brew）と、合うものがなければ版の点検で落ちることを確かめる。"""
import stat
import sys
import unittest

from tests.support import TempBuildTree

WANT = "3.99"


def _script(path, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("#!/bin/sh\n" + body, encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IXUSR)
    return path


def _fake_python(path, version):
    """--version だけ偽の版を返し、ほかは本物の処理系に渡す。"""
    return _script(path, f'if [ "$1" = --version ]; then echo "Python {version}"; exit 0; fi\nexec "{sys.executable}" "$@"\n')


class Tc070CheckBuild(unittest.TestCase):
    def setUp(self):
        self.tree = TempBuildTree()
        self.addCleanup(self.tree.cleanup)
        self.tree.write(".python-version", WANT + "\n")
        self.tree.write("dist/old.html", "old")
        self.fakes = self.tree.tmp / "fakes"
        self.marker = self.tree.tmp / "brew-called"
        _fake_python(self.fakes / "python3", "3.11.0")  # 合わない版

    def _env(self, **extra):
        env = {"PATH": f"{self.fakes}:/usr/bin:/bin", "PYTHONDONTWRITEBYTECODE": "1"}
        env.update(extra)
        return env

    def _fake_brew(self):
        prefix = self.tree.tmp / "brewprefix"
        _script(self.fakes / "brew", f'''case "$1" in
  --prefix) echo "{prefix}" ;;
  install) echo called >> "{self.marker}"
    mkdir -p "{prefix}/bin"
    cat > "{prefix}/bin/python{WANT}" <<'EOF'
#!/bin/sh
if [ "$1" = --version ]; then echo "Python {WANT}.0"; exit 0; fi
exec "{sys.executable}" "$@"
EOF
    chmod +x "{prefix}/bin/python{WANT}" ;;
esac
''')

    def _dist_before(self):
        return sorted(p.name for p in (self.tree.root / "dist").iterdir())

    def _assert_clean(self):
        self.assertEqual(self._dist_before(), ["old.html"])  # 木の dist/ に触らない

    def test_tc070_picks_versioned_python_on_path(self):
        _fake_python(self.fakes / f"python{WANT}", f"{WANT}.0")
        code, err = self.tree.check_build(self._env())
        self.assertEqual(code, 0, err)
        self.assertIn("build: ページの生成", err)
        self._assert_clean()
        self.assertFalse(self.marker.exists())

    def test_tc070_ignores_outer_deny_list_and_does_not_print_path(self):
        _fake_python(self.fakes / f"python{WANT}", f"{WANT}.0")
        missing = self.tree.tmp / "fake-missing-list.txt"
        code, err = self.tree.check_build(self._env(DENY_LIST_FILE=str(missing)))
        self.assertEqual(code, 0, err)
        self.assertNotIn(str(missing), err)
        self.assertNotIn(str(self.tree.tmp), err)
        self._assert_clean()

    def test_tc070_picks_runner_tool_cache(self):
        cache = self.tree.tmp / "toolcache"
        _fake_python(cache / "Python" / f"{WANT}.1" / "x64" / "bin" / f"python{WANT}", f"{WANT}.1")
        self._fake_brew()
        code, err = self.tree.check_build(self._env(RUNNER_TOOL_CACHE=str(cache), CI="true"))
        self.assertEqual(code, 0, err)
        self.assertFalse(self.marker.exists())  # brew は呼ばれない
        self._assert_clean()

    def test_tc070_installs_with_brew_only_in_ci(self):
        self._fake_brew()
        code, err = self.tree.check_build(self._env(CI="true"))
        self.assertEqual(code, 0, err)
        self.assertTrue(self.marker.exists())
        self._assert_clean()

    def test_tc070_no_matching_python_fails_at_version_check(self):
        self._fake_brew()
        code, err = self.tree.check_build(self._env())  # CI なし
        self.assertNotEqual(code, 0)
        self.assertIn("版の点検:", err)
        self.assertNotIn("build: ページの生成", err)
        self.assertFalse(self.marker.exists())  # CI でなければ brew を呼ばない
        self._assert_clean()


if __name__ == "__main__":
    unittest.main()
