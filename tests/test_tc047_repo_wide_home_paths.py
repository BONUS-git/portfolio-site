import os
import unittest

from tests.support import TempRepo

# 偽の値は文字列をつないで組み立てる（S-16 の点検がこのファイル自身に当たらないように）
NAME = "fake" + "user"
HOME_FORMS = {
    "mac": "/" + "Users" + "/" + NAME + "/work",
    "linux": "/" + "home" + "/" + NAME + "/work",
    "root": "/" + "root",
    "windows": "C:" + "\\" + "Users" + "\\" + NAME,
    "file-url": "file://" + "/" + "home" + "/" + NAME + "/x",
}


class Tc047RepoWideHomePaths(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo()
        self.addCleanup(self.repo.cleanup)

    def test_tc047_home_path_forms_fail(self):
        for name, form in HOME_FORMS.items():
            with self.subTest(name=name):
                self.repo.write("docs/path.md", "置き場: " + form + "\n")
                rc, err = self.repo.check()
                self.assertNotEqual(rc, 0)
                self.assertIn("S-16: docs/path.md: C4", err)
                self.assertNotIn(NAME, err)  # 値は出さない

    def test_tc047_symlink_target_is_checked(self):
        os.symlink(HOME_FORMS["linux"], self.repo.root / "link")
        rc, err = self.repo.check()
        self.assertNotEqual(rc, 0)
        self.assertIn("S-16: link: C4", err)

    def test_tc047_non_utf8_file_is_checked(self):
        self.repo.write("docs/bin.dat", b"\xff\xfe\x00 " + HOME_FORMS["mac"].encode("utf-8") + b"\n")
        rc, err = self.repo.check()
        self.assertNotEqual(rc, 0)
        self.assertIn("S-16: docs/bin.dat: C4", err)

    def test_tc047_fixtures_are_not_counted(self):
        self.repo.write("tests/fixtures/fake-values.txt", HOME_FORMS["mac"] + "\n" + "ghp" + "_" + "Abcd1234Efgh5678\n")
        rc, err = self.repo.check()
        self.assertEqual(rc, 0, err)

    def test_tc047_fake_marks_are_not_counted(self):
        for name, text in {
            "fake-prefix-path": "/" + "home" + "/FAKE-" + NAME + "/work",
            "example-invalid-path": "/" + "Users" + "/example.invalid",
            "fake-prefix-credential": "tok" + "en=" + "FAKE-abc123def",
        }.items():
            with self.subTest(name=name):
                self.repo.write("docs/fake.md", "値: " + text + "\n")
                rc, err = self.repo.check()
                self.assertEqual(rc, 0, err)

    def test_tc047_fake_mark_does_not_widen_beyond_the_hit(self):
        # 当たった範囲の外の FAKE- では免れない（日本語の文は空白で区切られない）
        self.repo.write("docs/near.md", "置き場は" + HOME_FORMS["linux"] + "の隣に FAKE-x がある\n")
        rc, err = self.repo.check()
        self.assertNotEqual(rc, 0)
        self.assertIn("S-16: docs/near.md: C4", err)


if __name__ == "__main__":
    unittest.main()
