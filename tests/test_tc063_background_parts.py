"""TC-063: assets/background.jpg があれば、モックの画像とバイトが同じ（ないときは通す）。
画像は本物を写さず、一時のレポジトリに偽のバイトを置いて確かめる。"""
import tempfile
import unittest
from pathlib import Path

from tests import check_design
from tests.support import ROOT

SOURCE = check_design.BACKGROUND_SOURCE
TARGET = check_design.BACKGROUND
FAKE = b"FAKE-JPEG-0001"


class Tc063BackgroundParts(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        (self.repo / SOURCE).parent.mkdir(parents=True)
        (self.repo / SOURCE).write_bytes(FAKE)
        (self.repo / "assets").mkdir()
        self.target = self.repo / TARGET

    def test_tc063_absent_passes(self):
        self.assertEqual(check_design.check_background(self.repo), [])

    def test_tc063_same_bytes_pass(self):
        self.target.write_bytes(FAKE)
        self.assertEqual(check_design.check_background(self.repo), [])

    def test_tc063_different_bytes_fail_without_leaking_bytes(self):
        self.target.write_bytes(b"FAKE-JPEG-0002")
        problems = check_design.check_background(self.repo)
        self.assertEqual(problems, [f"TC-063: {TARGET}: モックの画像とバイトが違う"])
        self.assertNotIn("FAKE-JPEG", "".join(problems))

    def test_tc063_truncated_file_fails(self):
        self.target.write_bytes(FAKE[:5])
        self.assertEqual(check_design.check_background(self.repo), [f"TC-063: {TARGET}: モックの画像とバイトが違う"])

    def test_tc063_symlink_fails(self):
        (self.repo / "other.jpg").write_bytes(FAKE)
        self.target.symlink_to(self.repo / "other.jpg")
        self.assertEqual(check_design.check_background(self.repo), [f"TC-063: {TARGET}: 記号リンク"])

    def test_tc063_directory_fails(self):
        self.target.mkdir()
        self.assertEqual(check_design.check_background(self.repo), [f"TC-063: {TARGET}: ファイルでない"])

    def test_tc063_missing_mock_image_fails(self):
        (self.repo / SOURCE).unlink()
        self.assertEqual(check_design.check_background(self.repo), [f"TC-063: {SOURCE}: ファイルがない"])

    def test_tc063_real_repo_passes(self):
        self.assertEqual(check_design.check_background(ROOT), [])


if __name__ == "__main__":
    unittest.main()
