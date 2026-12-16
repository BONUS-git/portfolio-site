import unittest
from pathlib import Path

from tests.support import PrBaseMixin

BODY_MARKER = "FAKE-body-marker"


class Tc036OutsideContentCheck(PrBaseMixin, unittest.TestCase):
    def _commit_content(self):
        self.touch_content()
        self.repo.commit_all("content only")

    def test_tc036_content_only_passes(self):
        self._commit_content()
        rc, err = self.run_check()
        self.assertEqual(rc, 0, err)

    def test_tc036_no_change_passes(self):
        rc, err = self.run_check()
        self.assertEqual(rc, 0, err)

    def test_tc036_outside_added_fails_with_path_and_item_only(self):
        self._commit_content()
        self.repo.write("docs/outside.md", BODY_MARKER + "\n")
        self.repo.commit_all("outside")
        rc, err = self.run_check()
        self.assertNotEqual(rc, 0)
        self.assertIn("S-15: docs/outside.md: content/ の外", err)
        for leaked in (BODY_MARKER, "diff --git", "+++", "content/text"):
            self.assertNotIn(leaked, err)

    def test_tc036_outside_deleted_fails(self):
        (self.repo.root / "docs" / "keep.md").unlink()
        self.repo.commit_all("delete outside")
        rc, err = self.run_check()
        self.assertNotEqual(rc, 0)
        self.assertIn("S-15: docs/keep.md: content/ の外", err)

    def test_tc036_rename_into_content_fails(self):
        self.repo.git("mv", "docs/keep.md", "content/text/moved.md")
        self.repo.commit_all("rename into content")
        rc, err = self.run_check()
        self.assertNotEqual(rc, 0)
        self.assertIn("S-15: docs/keep.md: content/ の外", err)

    def test_tc036_top_level_file_named_content_fails(self):
        self.repo.write("content2.md", "架空。\n")
        self.repo.commit_all("lookalike")
        rc, err = self.run_check()
        self.assertNotEqual(rc, 0)
        self.assertIn("S-15: content2.md: content/ の外", err)

    def test_tc036_origin_tracking_branch_is_used(self):
        self.repo.git("update-ref", "refs/remotes/origin/main", "main")
        self.repo.git("branch", "-D", "main")
        self._commit_content()
        rc, err = self.run_check()
        self.assertEqual(rc, 0, err)
        self.repo.write("docs/outside.md", "架空。\n")
        self.repo.commit_all("outside")
        rc, err = self.run_check()
        self.assertNotEqual(rc, 0)
        self.assertIn("S-15: docs/outside.md: content/ の外", err)

    def test_tc036_empty_value_fails(self):
        rc, err = self.run_check("")
        self.assertNotEqual(rc, 0)
        self.assertIn("S-15: CHECK_PR_BASE: 空", err)

    def test_tc036_dash_values_fail(self):
        target = Path(self.repo.tmp) / "x"
        for value in ("-", "-main", "--output=" + str(target)):
            with self.subTest(value=value):
                rc, err = self.run_check(value)
                self.assertNotEqual(rc, 0)
                self.assertIn("S-15: CHECK_PR_BASE: - で始まる", err)
                self.assertFalse(target.exists())

    def test_tc036_missing_branch_fails(self):
        rc, err = self.run_check("no-such-branch")
        self.assertNotEqual(rc, 0)
        self.assertIn("S-15:", err)
        self.assertNotIn("no-such-branch", err)

    def test_tc036_bad_ref_format_fails(self):
        rc, err = self.run_check("main..x")
        self.assertNotEqual(rc, 0)
        self.assertIn("S-15: CHECK_PR_BASE: 枝の名前の形でない", err)

    def test_tc036_unrelated_history_fails(self):
        self.repo.git("checkout", "-q", "--orphan", "unrelated")
        self.repo.write("content/note.md", "架空。\n")
        self.repo.commit_all("orphan")
        rc, err = self.run_check()
        self.assertNotEqual(rc, 0)
        self.assertIn("分かれ目が求められない", err)


if __name__ == "__main__":
    unittest.main()
