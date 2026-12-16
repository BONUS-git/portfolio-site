"""TC-001: モックの 5 画面と style.css があり、ダークテーマの記述がある。本物を一時の場所に写して壊す。"""
import shutil
import tempfile
import unittest
from pathlib import Path

from tests import check_design
from tests.support import ROOT

MOCK = ".ai/design/mock/ac-timeline"


class Tc001MockFiles(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        shutil.copytree(ROOT / MOCK, self.repo / MOCK)
        shutil.copy(ROOT / ".ai/design/notes.md", self.repo / ".ai/design/notes.md")

    def test_tc001_real_files_pass(self):
        self.assertEqual(check_design.check_mock(ROOT), [])

    def test_tc001_each_missing_file_fails(self):
        for name in check_design.MOCK_FILES:
            with self.subTest(name=name):
                path = self.repo / MOCK / name
                data = path.read_bytes()
                path.unlink()
                problems = check_design.check_mock(self.repo)
                self.assertEqual(problems, [f"TC-001: {MOCK}/{name}: ファイルがない"])
                path.write_bytes(data)

    def test_tc001_empty_file_fails(self):
        (self.repo / MOCK / "metrics.html").write_text("\n", encoding="utf-8")
        self.assertEqual(check_design.check_mock(self.repo), [f"TC-001: {MOCK}/metrics.html: 空"])

    def test_tc001_css_without_dark_fails(self):
        css = self.repo / MOCK / "style.css"
        css.write_text(css.read_text(encoding="utf-8").replace("color-scheme: dark", "color-scheme: light"), encoding="utf-8")
        self.assertEqual(check_design.check_mock(self.repo), [f"TC-001: {MOCK}/style.css: ダークテーマの記述がない"])

    def test_tc001_notes_without_dark_fails(self):
        notes = self.repo / ".ai/design/notes.md"
        notes.write_text(notes.read_text(encoding="utf-8").replace("ダーク", "暗い"), encoding="utf-8")
        self.assertEqual(check_design.check_mock(self.repo), ["TC-001: .ai/design/notes.md: ダークテーマの記述がない"])

    def test_tc001_missing_notes_fails(self):
        (self.repo / ".ai/design/notes.md").unlink()
        self.assertEqual(check_design.check_mock(self.repo), ["TC-001: .ai/design/notes.md: ファイルがない"])


if __name__ == "__main__":
    unittest.main()
