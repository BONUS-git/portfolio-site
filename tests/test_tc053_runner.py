import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from tests.support import ROOT

_OK = "import unittest\nclass T(unittest.TestCase):\n    def test_tc900_ok(self):\n        self.assertTrue(True)\n"
_NG = "import unittest\nclass U(unittest.TestCase):\n    def test_tc901_ng(self):\n        self.assertTrue(False)\n"


def _runner(start, junit):
    return subprocess.run(
        [sys.executable, "-m", "tests.run_tests", "--start-dir", str(start), "--junit", str(junit)],
        cwd=ROOT, capture_output=True, text=True, env={"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"},
    )


class Tc053Runner(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="ps068-run-")
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name) / "t"
        self.dir.mkdir()

    def test_tc053_passing_tests_exit_0_and_write_junit(self):
        (self.dir / "test_a.py").write_text(_OK)
        xml = Path(self.tmp.name) / "out" / "r.xml"
        p = _runner(self.dir, xml)
        self.assertEqual(p.returncode, 0, p.stderr)
        root = ET.parse(xml).getroot()
        self.assertEqual(root.get("failures"), "0")
        self.assertEqual([c.get("name") for c in root.iter("testcase")], ["test_tc900_ok"])

    def test_tc053_failing_test_exits_1_and_is_recorded(self):
        (self.dir / "test_a.py").write_text(_OK)
        (self.dir / "test_b.py").write_text(_NG)
        xml = Path(self.tmp.name) / "r.xml"
        p = _runner(self.dir, xml)
        self.assertEqual(p.returncode, 1)
        root = ET.parse(xml).getroot()
        self.assertEqual(root.get("failures"), "1")
        self.assertEqual(len(list(root.iter("failure"))), 1)


if __name__ == "__main__":
    unittest.main()
