"""TC-064: --require-background のとき、assets/background.jpg が実在し、モックの画像とバイトが同じ。
偽のバイトを一時の場所に置いて確かめるほか、本物のレポジトリも確かめる。"""
import shutil
import tempfile
import unittest
from pathlib import Path

from tests import check_design
from tests.support import ROOT
from tests.test_tc061_compare_shape import pending, run_cli

COMPARE = ".ai/design/compare.md"
MOCK = ".ai/design/mock/ac-timeline"
SOURCE = check_design.BACKGROUND_SOURCE
TARGET = check_design.BACKGROUND
FAKE = b"FAKE-JPEG-0001"


class Tc064BackgroundRequired(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        shutil.copytree(ROOT / MOCK, self.repo / MOCK)
        shutil.copy(ROOT / ".ai/design/notes.md", self.repo / ".ai/design/notes.md")
        # 12 枚の PNG は一時のレポジトリにないので、比べの表は未の形に戻して使う
        (self.repo / COMPARE).write_text(pending((ROOT / COMPARE).read_text(encoding="utf-8")), encoding="utf-8")
        (self.repo / SOURCE).parent.mkdir(parents=True, exist_ok=True)
        (self.repo / SOURCE).write_bytes(FAKE)
        (self.repo / "assets").mkdir()
        self.target = self.repo / TARGET

    def test_tc064_absent_fails_when_required(self):
        self.assertEqual(check_design.check_background(self.repo, require=True), [f"TC-064: {TARGET}: ファイルがない"])

    def test_tc064_different_bytes_fail_when_required(self):
        self.target.write_bytes(b"FAKE-JPEG-0002")
        self.assertEqual(check_design.check_background(self.repo, require=True),
                         [f"TC-064: {TARGET}: モックの画像とバイトが違う"])

    def test_tc064_same_bytes_pass_when_required(self):
        self.target.write_bytes(FAKE)
        self.assertEqual(check_design.check_background(self.repo, require=True), [])

    def test_tc064_real_repo_background_matches_mock(self):
        self.assertEqual(check_design.check_background(ROOT, require=True), [])

    def test_tc064_cli_exit_values(self):
        code, out, err = run_cli("--repo", str(self.repo), "--require-background")
        self.assertEqual((code, out), (1, ""))
        self.assertIn(f"TC-064: {TARGET}: ファイルがない", err)
        self.target.write_bytes(FAKE)
        self.assertEqual(run_cli("--repo", str(self.repo), "--require-background"), (0, "", ""))
        self.assertEqual(run_cli("--repo", str(self.repo)), (0, "", ""))


if __name__ == "__main__":
    unittest.main()
