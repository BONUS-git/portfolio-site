"""TC-069: ビルドの入口の名前（TC-050 の部品）。確認の環境の決まった形は `scripts/build.sh` があると、
一覧（DENY_LIST_FILE）を渡さずにそれを動かして赤くなる（PS-121）。入口は `scripts/build-site.sh` だけにする。"""
import unittest

from tests.support import ROOT


class Tc069BuildEntryName(unittest.TestCase):
    def test_tc069_no_scripts_build_sh(self):
        self.assertFalse((ROOT / "scripts" / "build.sh").exists(),
                         "scripts/build.sh は置かない（入口は scripts/build-site.sh）")

    def test_tc069_build_site_sh_is_the_entry(self):
        entry = ROOT / "scripts" / "build-site.sh"
        self.assertTrue(entry.is_file())
        self.assertFalse(entry.is_symlink())


if __name__ == "__main__":
    unittest.main()
