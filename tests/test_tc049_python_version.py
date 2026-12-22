import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT

SCRIPT = ROOT / "scripts" / "check-python-version.sh"


def _run(vfile, py="python3"):
    p = subprocess.run(["sh", str(SCRIPT), str(vfile), str(py)], capture_output=True, text=True)
    return p.returncode, p.stderr


class Tc049PythonVersion(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="ps068-ver-")
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)

    def _fake_python(self, version):
        p = self.dir / "fakepy"
        p.write_text(f"#!/bin/sh\necho 'Python {version}'\n", encoding="utf-8")
        p.chmod(p.stat().st_mode | stat.S_IXUSR)
        return p

    def test_tc049_python_version_file_is_one_line_major_minor(self):
        self.assertRegex((ROOT / ".python-version").read_bytes(), rb"\A[0-9]+\.[0-9]+\n\Z")

    def test_tc049_match_passes(self):
        v = self.dir / "v"
        v.write_text("3.11\n")
        code, _ = _run(v, self._fake_python("3.11.9"))
        self.assertEqual(code, 0)

    def test_tc049_mismatch_fails(self):
        v = self.dir / "v"
        v.write_text("3.12\n")
        code, err = _run(v, self._fake_python("3.11.9"))
        self.assertEqual(code, 1)
        self.assertIn("版の点検:", err)

    def test_tc049_missing_file_fails(self):
        code, err = _run(self.dir / "none")
        self.assertEqual(code, 1)
        self.assertIn("版の点検:", err)

    def test_tc049_bad_shape_fails(self):
        v = self.dir / "v"
        v.write_text("3.12\n3.11\n")
        self.assertEqual(_run(v)[0], 1)
        v.write_text("latest\n")
        self.assertEqual(_run(v)[0], 1)

    def test_tc049_current_python_matches_repo_file(self):
        want = (ROOT / ".python-version").read_text().strip()
        self.assertEqual("%d.%d" % sys.version_info[:2], want)


if __name__ == "__main__":
    unittest.main()
