import re
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, build_pages, dump, load, run_build, run_verify, temp_content


class Tc034UpdatesVerification(unittest.TestCase):
    def _content(self, edit):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        v = load(d / "updates.json")
        edit(v)
        dump(d / "updates.json", v)
        return d

    def test_tc034_missing_verification_fails_schema(self):
        code, err = run_verify(self._content(lambda v: v[0].pop("verification")))
        self.assertEqual(code, 1)
        self.assertIn("updates.json: $[0]: スキーマ", err)

    def test_tc034_value_other_than_passed_fails_schema(self):
        for bad in ("failed", "pending", "PASSED", "", True):
            code, err = run_verify(self._content(lambda v: v[0].update(verification=bad)))
            self.assertEqual(code, 1, bad)
            self.assertIn("updates.json: $[0].verification: スキーマ", err)

    def test_tc034_build_alone_also_refuses_unverified_record(self):
        d = self._content(lambda v: v[2].update(verification="failed"))
        tmp = Path(tempfile.mkdtemp(prefix="ps078-"))
        self.addCleanup(lambda: __import__("shutil").rmtree(tmp, ignore_errors=True))
        code, err = run_build(d, tmp / "dist")
        self.assertEqual(code, 1)
        self.assertIn("updates.json: $[2].verification: 生成", err)
        self.assertFalse((tmp / "dist" / "updates.html").exists())
        d = self._content(lambda v: v[1].pop("verification"))
        code, err = run_build(d, tmp / "dist2")
        self.assertEqual(code, 1)
        self.assertIn("updates.json: $[1].verification: 生成", err)

    def test_tc034_history_shows_passed_badge_for_every_record(self):
        out, cleanup = build_pages(CONTENT)
        self.addCleanup(cleanup)
        page = (out / "updates.html").read_text(encoding="utf-8")
        n = len(load(CONTENT / "updates.json"))
        self.assertGreaterEqual(n, 1)
        self.assertEqual(page.count('<span class="tag tag-ok">公開前検証: 通過</span>'), n)
        history = re.search(r'<ol class="ulist">(.*?)</ol>', page, re.S).group(1)
        self.assertEqual(len(re.findall(r"<li><time ", history)), n)
        self.assertNotIn("マスター確認済み", page)
        self.assertNotIn("マスターが確かめてから反映", page)


if __name__ == "__main__":
    unittest.main()
