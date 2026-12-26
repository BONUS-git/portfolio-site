"""TC-105: モックの 6 画面（updates.html を含む）がある。本物を一時の場所に写して壊す。"""
import contextlib
import io
import shutil
import tempfile
import unittest
from pathlib import Path

from tests import check_design
from tests.support import ROOT

MOCK = ".ai/design/mock/ac-timeline"


class Tc105MockScreens(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        shutil.copytree(ROOT / MOCK, self.repo / MOCK)
        shutil.copy(ROOT / ".ai/design/notes.md", self.repo / ".ai/design/notes.md")

    def test_tc105_real_files_pass(self):
        self.assertEqual(check_design.check_screens(ROOT), [])

    def test_tc105_six_screens(self):
        self.assertEqual(len(check_design.MOCK_SCREENS), 6)
        self.assertEqual(len(set(check_design.MOCK_SCREENS)), 6)
        self.assertIn("updates.html", check_design.MOCK_SCREENS)

    def test_tc105_each_missing_screen_fails(self):
        for name in check_design.MOCK_SCREENS:
            with self.subTest(name=name):
                path = self.repo / MOCK / name
                data = path.read_bytes()
                path.unlink()
                self.assertEqual(check_design.check_screens(self.repo), [f"TC-105: {MOCK}/{name}: ファイルがない"])
                path.write_bytes(data)

    def test_tc105_missing_updates_leaves_tc001_alone(self):
        (self.repo / MOCK / "updates.html").unlink()
        self.assertEqual(check_design.check_screens(self.repo), [f"TC-105: {MOCK}/updates.html: ファイルがない"])
        self.assertEqual(check_design.check_mock(self.repo), [])

    def test_tc105_empty_updates_fails(self):
        (self.repo / MOCK / "updates.html").write_text("\n", encoding="utf-8")
        self.assertEqual(check_design.check_screens(self.repo), [f"TC-105: {MOCK}/updates.html: 空"])

    def test_tc105_main_reports_to_stderr(self):
        (self.repo / MOCK / "updates.html").unlink()
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code = check_design.main(["--repo", str(self.repo)])
        self.assertEqual(code, 1)
        self.assertIn(f"TC-105: {MOCK}/updates.html: ファイルがない", err.getvalue().splitlines())


if __name__ == "__main__":
    unittest.main()
