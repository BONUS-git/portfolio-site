"""scripts/build-site.sh の DENY_LIST_FILE の断る条件（TC-050）。"""
import unittest

from tests.support import TempBuildTree

FAKE_LINE = "FAKE-" + "zz-only-in-list"


class Tc050BuildListFile(unittest.TestCase):
    def setUp(self):
        self.tree = TempBuildTree()
        self.addCleanup(self.tree.cleanup)
        self.tree.write("dist/old.html", "old")
        self.secret_dir = self.tree.tmp / "fake-dir"
        self.secret_dir.mkdir()

    def _refused(self, list_path, reason):
        code, err = self.tree.build(deny_list=list_path)
        self.assertNotEqual(code, 0, err)
        self.assertIn(f"DENY_LIST_FILE: {reason}", err)
        self.assertNotIn("build: ページの生成", err)  # 生成に進まない
        self.assertFalse((self.tree.root / "dist").exists())
        self.assertNotIn(FAKE_LINE, err)  # 一覧の行の中身を出さない
        if list_path:
            self.assertNotIn(str(list_path), err)  # パスも出さない

    def test_tc050_not_passed_is_refused(self):
        self._refused(None, "渡っていない")

    def test_tc050_empty_is_refused(self):
        self._refused("", "渡っていない")

    def test_tc050_missing_path_is_refused(self):
        self._refused(self.tree.tmp / "fake-missing.txt", "読めない")

    def test_tc050_directory_is_refused(self):
        self._refused(self.secret_dir, "読めない")

    def test_tc050_no_counted_lines_is_refused(self):
        f = self.tree.tmp / "fake-empty.txt"
        f.write_text("# コメントだけ\n" + "\n", encoding="utf-8")
        self._refused(f, "数える行がない")

    def test_tc050_failure_output_does_not_print_list_lines(self):
        f = self.tree.tmp / "fake-list.txt"
        f.write_text("# メモ\n" + FAKE_LINE + "\n", encoding="utf-8")
        p = self.tree.root / "content" / "overview.json"
        p.write_text(p.read_text(encoding="utf-8").replace("自動で開発を進め", "前置き " + FAKE_LINE + " 自動で開発を進め"),
                     encoding="utf-8")
        code, err = self.tree.build(deny_list=f)
        self.assertNotEqual(code, 0)
        self.assertIn("overview.json: $.tagline: C3", err)
        self.assertNotIn("build: ページの生成", err)
        self.assertFalse((self.tree.root / "dist").exists())
        for secret in (FAKE_LINE, str(f), "メモ"):
            self.assertNotIn(secret, err)

    def test_tc050_fake_list_reaches_verify_and_generation(self):
        code, err = self.tree.build()  # 偽の一覧（tests/fixtures/deny-list.fake.txt）
        self.assertEqual(code, 0, err)
        self.assertIn("build: ページの生成", err)
        self.assertTrue((self.tree.root / "dist" / "index.html").is_file())


if __name__ == "__main__":
    unittest.main()
