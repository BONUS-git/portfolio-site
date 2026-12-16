import sys
import unittest

from tests.support import PrBaseMixin

# 偽の値は文字列をつないで組み立てる（S-16 の点検がこのファイル自身に当たらないように）。S-16 は FAKE- を数えない
FAKE_ASSIGN = "pass" + "word" + "=" + "FAKE-0000"


class Tc037OutsideCheckOrder(PrBaseMixin, unittest.TestCase):
    def _outside(self):
        self.repo.write("docs/outside.md", "架空。\n")
        self.repo.commit_all("outside")

    def test_tc037_absent_does_not_run(self):
        self._outside()
        rc, err = self.run_check(None)
        self.assertEqual(rc, 0, err)
        self.assertNotIn("S-15", err)

    def test_tc037_absent_does_not_run_without_main_branch(self):
        self._outside()
        self.repo.git("branch", "-m", "main", "renamed")
        rc, err = self.run_check(None)
        self.assertEqual(rc, 0, err)
        self.assertNotIn("S-15", err)

    def test_tc037_runs_whatever_the_branch_name(self):
        self.repo.git("branch", "release/1", "main")
        self._outside()
        for name in (self.WORK_BRANCH, "main-copy", "feature/x", None):
            with self.subTest(branch=name):
                if name is None:
                    self.repo.git("checkout", "-q", "--detach")
                elif name != self.WORK_BRANCH:
                    self.repo.git("checkout", "-q", "-B", name, self.WORK_BRANCH)
                rc, err = self.run_check("release/1")
                self.assertNotEqual(rc, 0)
                self.assertIn("S-15: docs/outside.md: content/ の外", err)

    def test_tc037_version_check_comes_first(self):
        self._outside()
        major, minor = sys.version_info[:2]
        self.repo.write(".python-version", "%d.%d\n" % (major, minor + 1))
        rc, err = self.run_check()
        self.assertNotEqual(rc, 0)
        self.assertIn("版の点検:", err)
        self.assertNotIn("S-15", err)

    def _put_credential(self):
        import json
        p = self.repo.root / "content" / "developer.json"
        v = json.loads(p.read_text(encoding="utf-8"))
        v["strengths"][0] = "前置き " + FAKE_ASSIGN + " 後ろ"
        p.write_text(json.dumps(v, ensure_ascii=False), encoding="utf-8")

    def test_tc037_outside_check_before_publish_verify(self):
        self._put_credential()
        self._outside()
        rc, err = self.run_check()
        self.assertNotEqual(rc, 0)
        self.assertIn("S-15:", err)
        self.assertNotIn("C1", err)

    def test_tc037_publish_verify_runs_when_no_outside_change(self):
        self._put_credential()
        self.repo.commit_all("content only")
        rc, err = self.run_check()
        self.assertNotEqual(rc, 0)
        self.assertNotIn("S-15", err)
        self.assertTrue(any(l.endswith("developer.json: $.strengths[0]: C1") for l in err.splitlines()), err)


if __name__ == "__main__":
    unittest.main()
