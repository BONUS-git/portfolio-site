import unittest

from tests.support import TempBuildTree, dump, load

STAGES = ("build: 版の点検", "build: 公開前検証", "build: ページの生成", "build: ビルドの結果の検査", "build: ok")
FAKE_EMAIL = "fake.user" + "@" + "example.invalid"


class Tc022BuildScript(unittest.TestCase):
    def setUp(self):
        self.tree = TempBuildTree()
        self.addCleanup(self.tree.cleanup)
        # 前の生成の残り。失敗のときはこれも残さない
        self.tree.write("dist/old.html", "old")

    def _assert_failed_without_dist(self, code, err):
        self.assertNotEqual(code, 0, err)
        self.assertFalse((self.tree.root / "dist").exists(), "dist/ が残った")
        self.assertNotIn("build: ok", err)

    def test_tc022_stages_run_in_order_and_dist_has_index(self):
        code, err = self.tree.build()
        self.assertEqual(code, 0, err)
        marks = [line for line in err.splitlines() if line.startswith("build: ")]
        self.assertEqual(marks, list(STAGES))
        dist = self.tree.root / "dist"
        self.assertTrue((dist / "index.html").is_file())
        self.assertTrue((dist / "development.html").is_file())
        self.assertTrue((dist / "metrics.html").is_file())
        self.assertTrue((dist / "architecture.html").is_file())
        self.assertTrue((dist / "developer.html").is_file())
        self.assertTrue((dist / "updates.html").is_file())
        self.assertTrue((dist / "style.css").is_file())
        self.assertFalse((dist / "old.html").exists(), "前の生成の残りが消えていない")

    def test_tc022_verify_failure_stops_before_generation(self):
        p = self.tree.root / "content" / "developer.json"
        v = load(p)
        v["strengths"][0] = "連絡先 " + FAKE_EMAIL + " まで"
        dump(p, v)
        code, err = self.tree.build()
        self._assert_failed_without_dist(code, err)
        self.assertIn("developer.json: $.strengths[0]: C2", err)
        self.assertIn("build: 公開前検証", err)
        self.assertNotIn("build: ページの生成", err)
        self.assertNotIn(FAKE_EMAIL, err)

    def test_tc022_dist_check_failure_removes_dist(self):
        (self.tree.root / "assets" / "style.css").unlink()
        code, err = self.tree.build()
        self._assert_failed_without_dist(code, err)
        self.assertIn("build: ビルドの結果の検査", err)
        self.assertIn("style.css: $: dist", err)

    def test_tc022_python_version_mismatch_stops_first(self):
        self.tree.write(".python-version", "2.7\n")
        code, err = self.tree.build()
        self._assert_failed_without_dist(code, err)
        self.assertIn("版の点検: ", err)
        self.assertIn("2.7 と違う", err)
        self.assertNotIn("build: 公開前検証", err)

    def test_tc022_no_deny_list_file_fails(self):
        code, err = self.tree.build(deny_list=None)
        self._assert_failed_without_dist(code, err)
        self.assertIn("DENY_LIST_FILE: 渡っていない", err)


if __name__ == "__main__":
    unittest.main()
