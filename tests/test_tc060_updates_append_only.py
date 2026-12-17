import json
import unittest

from tests.support import PrBaseMixin

REL = "content/updates.json"
LINE = "S-23: content/updates.json: 追記だけ"
FAKE_MARKER = "FAKE-updates-marker"
NEW_RECORD = {
    "at": "2026-01-06T09:00:00+09:00",
    "section": "overview",
    "summary": "追記の架空のサンプルです。",
    "verification": "passed",
}


class Tc060UpdatesAppendOnly(PrBaseMixin, unittest.TestCase):
    def _load(self):
        return json.loads((self.repo.root / REL).read_text(encoding="utf-8"))

    def _save(self, records, **kw):
        self.repo.write(REL, json.dumps(records, ensure_ascii=False, **kw) + "\n")
        self.repo.commit_all("updates")

    def _assert_s23_only(self, rc, err):
        self.assertNotEqual(rc, 0)
        self.assertEqual(err.splitlines().count(LINE), 1, err)
        self.assertEqual([l for l in err.splitlines() if l.startswith("S-23")], [LINE], err)
        for leaked in (FAKE_MARKER, "概要の架空のサンプル", "Traceback"):
            self.assertNotIn(leaked, err)

    def test_tc060_append_passes(self):
        self._save(self._load() + [NEW_RECORD])
        rc, err = self.run_check()
        self.assertEqual(rc, 0, err)

    def test_tc060_no_change_passes(self):
        rc, err = self.run_check()
        self.assertEqual(rc, 0, err)

    def test_tc060_reformat_and_append_passes(self):
        self._save(self._load() + [NEW_RECORD], indent=2)
        rc, err = self.run_check()
        self.assertEqual(rc, 0, err)

    def test_tc060_rewrite_fails(self):
        recs = self._load()
        recs[0]["summary"] = FAKE_MARKER
        self._save(recs)
        self._assert_s23_only(*self.run_check())

    def test_tc060_reorder_fails(self):
        recs = self._load()
        recs[0], recs[1] = recs[1], recs[0]
        self._save(recs)
        self._assert_s23_only(*self.run_check())

    def test_tc060_delete_fails(self):
        for name, pick in (("middle", lambda r: r[:2] + r[3:]), ("last", lambda r: r[:-1]), ("all", lambda r: [])):
            with self.subTest(name=name):
                self.repo.git("checkout", "-q", "--", REL)
                self._save(pick(self._load()))
                self._assert_s23_only(*self.run_check())
                self.repo.git("reset", "-q", "--hard", "main")

    def test_tc060_prepend_fails(self):
        self._save([NEW_RECORD] + self._load())
        self._assert_s23_only(*self.run_check())

    def test_tc060_file_removed_fails(self):
        (self.repo.root / REL).unlink()
        self.repo.commit_all("remove")
        self._assert_s23_only(*self.run_check())

    def test_tc060_not_array_fails(self):
        for name, text in (("object", "{}\n"), ("broken", "[{\n")):
            with self.subTest(name=name):
                self.repo.write(REL, text)
                self.repo.commit_all("bad")
                self._assert_s23_only(*self.run_check())
                self.repo.git("reset", "-q", "--hard", "main")

    def test_tc060_symlink_fails(self):
        (self.repo.root / REL).unlink()
        (self.repo.root / REL).symlink_to("../docs/keep.md")
        self.repo.commit_all("symlink")
        self._assert_s23_only(*self.run_check())

    def test_tc060_base_without_file_passes(self):
        self.repo.git("checkout", "-q", "main")
        (self.repo.root / REL).unlink()
        self.repo.commit_all("base without updates")
        self.repo.git("checkout", "-q", self.WORK_BRANCH)
        self.repo.git("rebase", "-q", "main")
        self._save([NEW_RECORD])
        rc, err = self.run_check()
        self.assertEqual(rc, 0, err)
        self.assertNotIn("S-23", err)

    def test_tc060_absent_does_not_run(self):
        recs = self._load()
        recs[0]["summary"] = "書き換えた架空の要約。"
        self._save(recs)
        rc, err = self.run_check(None)
        self.assertEqual(rc, 0, err)
        self.assertNotIn("S-23", err)

    def test_tc060_outside_check_comes_first(self):
        recs = self._load()
        recs[0]["summary"] = "書き換えた架空の要約。"
        self.repo.write("docs/outside.md", "架空。\n")
        self._save(recs)
        rc, err = self.run_check()
        self.assertNotEqual(rc, 0)
        self.assertIn("S-15:", err)
        self.assertNotIn("S-23", err)

    def test_tc060_runs_before_publish_verify(self):
        recs = self._load()
        recs[0]["summary"] = "FAKE-顧客X社"  # 拒否の一覧（偽）の語。③ の公開前検証（C3）なら断る値
        self._save(recs)
        rc, err = self.run_check()
        self.assertNotEqual(rc, 0)
        self.assertIn(LINE, err)
        self.assertNotIn("C3", err)


class Tc062AppendOnlyUnreadable(unittest.TestCase):
    """TC-062: 「読めない」の分岐を、append_only に直接パスを渡して確かめる（root でも飛ばさない）。"""

    def test_tc062_unreadable_fails(self):
        import tempfile
        from pathlib import Path

        from tools.verify.append_only import check_append_only

        with tempfile.TemporaryDirectory() as d:
            good = Path(d) / "good.json"
            good.write_text("[]\n", encoding="utf-8")
            missing = Path(d) / "missing.json"
            a_dir = Path(d) / "dir.json"
            a_dir.mkdir()
            bad_utf8 = Path(d) / "bad.json"
            bad_utf8.write_bytes(b"\xff\xfe[")
            for name, base, cur in (
                ("missing_base", missing, good),
                ("missing_current", good, missing),
                ("directory_current", good, a_dir),
                ("directory_base", a_dir, good),
                ("undecodable_current", good, bad_utf8),
            ):
                with self.subTest(name):
                    lines = check_append_only(str(base), str(cur))
                    self.assertEqual(len(lines), 1)
                    self.assertTrue(lines[0].startswith("S-23: "), lines)
                    self.assertTrue(lines[0].endswith(": 追記だけ"), lines)
            self.assertEqual(check_append_only(str(good), str(good)), [])


if __name__ == "__main__":
    unittest.main()
