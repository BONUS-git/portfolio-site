"""TC-069: ビルドの入口の形（TC-050・TC-070 の部品）。本物の入口 `scripts/build-site.sh` と、確認の環境の決まった形が
macOS で動かす確かめの入口 `scripts/build.sh`（ADR 0012）が、どちらも通常のファイルで、確かめの入口は一覧を
偽の一覧で渡して本物の入口を指す。"""
import unittest

from tests.support import ROOT


class Tc069BuildEntryName(unittest.TestCase):
    def test_tc069_both_entries_are_regular_files(self):
        for name in ("build-site.sh", "build.sh"):
            entry = ROOT / "scripts" / name
            self.assertTrue(entry.is_file(), name)
            self.assertFalse(entry.is_symlink(), name)

    def test_tc069_check_build_points_at_real_entry_with_fake_list(self):
        text = (ROOT / "scripts" / "build.sh").read_text(encoding="utf-8")
        self.assertIn("scripts/build-site.sh", text)
        self.assertIn("tests/fixtures/deny-list.fake.txt", text)
        self.assertIn("unset DENY_LIST_FILE", text)


if __name__ == "__main__":
    unittest.main()
