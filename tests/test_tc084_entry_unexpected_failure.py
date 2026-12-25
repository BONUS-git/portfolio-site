"""TC-084: 入口が想定外の例外を 1 行と終了の値 1 にする（標準ライブラリだけ）。"""
import contextlib
import io
import subprocess
import sys
import unittest
from unittest import mock

from tests.support import CONTENT, FAKE_LIST, ROOT
from tools.build import __main__ as build_entry
from tools.verify import __main__ as verify_entry

FAKE_PATH = "/" + "home" + "/FAKE-user/FAKE-work/secret.json"
VERIFY_LINE = "tools.verify: 想定外の失敗"
BUILD_LINE = "tools.build: 想定外の失敗"

RUNNER = """
import sys
from unittest import mock
{imports}
def boom(*a, **k):
    raise RuntimeError({path!r})
with mock.patch.object(m, {target!r}, boom):
    sys.exit({call})
"""


def call_main(fn, *args, **kw):
    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        code = fn(*args, **kw)
    return code, err.getvalue()


def run_child(imports, target, call, env_extra=None):
    env = {"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"}
    env.update(env_extra or {})
    code = RUNNER.format(imports=imports, path=FAKE_PATH, target=target, call=call)
    p = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True, env=env)
    return p.returncode, p.stderr


class Tc084EntryUnexpectedFailure(unittest.TestCase):
    def assert_one_line(self, err, line):
        self.assertEqual(err, line + "\n")
        for bad in ("Traceback", FAKE_PATH, "FAKE-user", "RuntimeError", str(ROOT)):
            self.assertNotIn(bad, err)

    def test_tc084_verify_run_failure_gives_one_line(self):
        with mock.patch.object(verify_entry, "run", side_effect=RuntimeError(FAKE_PATH)):
            code, err = call_main(verify_entry.main, [str(CONTENT)], environ={"DENY_LIST_FILE": str(FAKE_LIST)})
        self.assertEqual(code, 1)
        self.assert_one_line(err, VERIFY_LINE)

    def test_tc084_verify_dist_failure_gives_one_line(self):
        with mock.patch.object(verify_entry.dist, "check", side_effect=RuntimeError(FAKE_PATH)):
            code, err = call_main(verify_entry.main, ["--dist", str(CONTENT)])
        self.assertEqual(code, 1)
        self.assert_one_line(err, VERIFY_LINE)

    def test_tc084_build_failure_gives_one_line(self):
        with mock.patch.object(build_entry, "generate", side_effect=RuntimeError(FAKE_PATH)):
            code, err = call_main(build_entry.main, [str(CONTENT), str(ROOT / "FAKE-out-not-created")])
        self.assertEqual(code, 1)
        self.assert_one_line(err, BUILD_LINE)

    def test_tc084_verify_subprocess_has_no_traceback(self):
        code, err = run_child(
            "from tools.verify import __main__ as m\n", "run",
            f"m.main([{str(CONTENT)!r}])", {"DENY_LIST_FILE": str(FAKE_LIST)})
        self.assertEqual(code, 1)
        self.assert_one_line(err, VERIFY_LINE)

    def test_tc084_build_subprocess_has_no_traceback(self):
        out = "/nonexistent-FAKE-out"
        code, err = run_child(
            "from tools.build import __main__ as m\n", "generate",
            f"m.main([{str(CONTENT)!r}, {out!r}])")
        self.assertEqual(code, 1)
        self.assert_one_line(err, BUILD_LINE)

    def test_tc084_verify_sample_passes_without_unexpected_line(self):
        code, err = call_main(verify_entry.main, [str(CONTENT)], environ={"DENY_LIST_FILE": str(FAKE_LIST)})
        self.assertEqual(code, 0)
        self.assertNotIn("想定外の失敗", err)

    def test_tc084_build_known_error_keeps_generate_line(self):
        with mock.patch.object(build_entry, "generate", side_effect=KeyError("x")):
            code, err = call_main(build_entry.main, [str(CONTENT), str(ROOT / "FAKE-out-not-created")])
        self.assertEqual(code, 1)
        self.assertEqual(err, "content: $: 生成\n")


if __name__ == "__main__":
    unittest.main()
