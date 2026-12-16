import os
import unittest

from tests.support import TempRepo


class Tc023CheckBuildTmp(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo()
        self.addCleanup(self.repo.cleanup)
        # check.sh の一時の場所（mktemp -d）を、このテストの専用の TMPDIR の下に出させる
        self.tmpdir = self.repo.tmp / "tmpdir"
        self.tmpdir.mkdir()
        self.repo.env["TMPDIR"] = str(self.tmpdir)

    def _leftovers(self):
        return sorted(os.listdir(self.tmpdir))

    def test_tc023_check_generates_in_temp_place_and_leaves_no_dist(self):
        code, err = self.repo.check()
        self.assertEqual(code, 0, err)
        self.assertFalse((self.repo.root / "dist").exists(), "dist/ ができた")
        self.assertEqual(self._leftovers(), [], "一時の場所が残った")

    def test_tc023_failed_generation_still_removes_temp_place(self):
        p = self.repo.root / "templates" / "index.html"
        p.write_text(p.read_text(encoding="utf-8") + "\n$fake_missing\n", encoding="utf-8")
        code, err = self.repo.check()
        self.assertNotEqual(code, 0)
        self.assertIn("ページの生成が失敗した", err)
        self.assertIn("templates/index.html: $: 生成", err)
        self.assertFalse((self.repo.root / "dist").exists())
        self.assertEqual(self._leftovers(), [], "失敗のあとに一時の場所が残った")

    def test_tc023_failed_dist_check_still_removes_temp_place(self):
        (self.repo.root / "assets" / "style.css").unlink()
        code, err = self.repo.check()
        self.assertNotEqual(code, 0)
        self.assertIn("ビルドの結果の検査が失敗した", err)
        self.assertFalse((self.repo.root / "dist").exists())
        self.assertEqual(self._leftovers(), [], "失敗のあとに一時の場所が残った")


if __name__ == "__main__":
    unittest.main()
