"""TC-092: 公開サイトの出力に管理・ログイン・フォーム・スクリプト・HTML と CSS と画像以外のファイルがない。
足すと `dist` が失敗する。失敗の出力はファイルの行だけで、足した中身を出さない。"""
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, build_pages, run_dist

MARKER = "FAKE-ADMIN-MARKER"
LINE = re.compile(r"^.+: \$: dist$")
ALLOWED = {".html", ".css", ".jpg", ".png", ".svg"}


class Tc092NoAdminOutput(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built, cleanup = build_pages(CONTENT)
        cls.addClassCleanup(cleanup)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dist = Path(tmp.name) / "dist"
        shutil.copytree(self.built, self.dist)

    def _put(self, rel, text=MARKER):
        p = self.dist / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def test_tc092_sample_has_only_allowed_kinds_and_no_admin_names(self):
        self.assertEqual(run_dist(self.dist), (0, ""))
        for p in self.dist.rglob("*"):
            rel = str(p.relative_to(self.dist)).lower()
            self.assertNotIn("admin", rel)
            self.assertNotIn("login", rel)
            if p.is_file():
                self.assertIn(p.suffix.lower(), ALLOWED)
                if p.suffix.lower() == ".html":
                    text = p.read_text(encoding="utf-8").lower()
                    for tag in ("<form", "<input", "<script"):
                        self.assertNotIn(tag, text)

    def _expect(self, lines):
        code, err = run_dist(self.dist)
        self.assertEqual(code, 1)
        self.assertEqual(sorted(err.strip().splitlines()), sorted(f"{self.dist / r}: $: dist" for r in lines))
        self.assertNotIn(MARKER, err)
        for line in err.strip().splitlines():
            self.assertRegex(line, LINE)

    def test_tc092_admin_like_additions_fail(self):
        cases = (
            (("admin.html", "login.html"), ("admin.html", "login.html")),
            (("admin.css", "login.png"), ("admin.css", "login.png")),
            (("admin/style.css",), ("admin",)),
            (("index.php", "app.js"), ("index.php", "app.js")),
            (("api/",), ("api",)),
            (("api/status.json",), ("api", "api/status.json")),
        )
        for adds, expected in cases:
            with self.subTest(adds=adds):
                for rel in adds:
                    if rel.endswith("/"):
                        (self.dist / rel).mkdir(parents=True, exist_ok=True)
                    else:
                        self._put(rel)
                self._expect(expected)
                for rel in adds:
                    target = self.dist / rel.split("/")[0]
                    if target.is_dir():
                        shutil.rmtree(target)
                    elif target.exists():
                        target.unlink()

    def test_tc092_nav_item_for_admin_page_fails(self):
        p = self.dist / "metrics.html"
        text = p.read_text(encoding="utf-8").replace("</ul></nav>", '<li><a href="admin.html">A</a></li></ul></nav>', 1)
        p.write_text(text, encoding="utf-8")
        self._expect(("metrics.html",))


if __name__ == "__main__":
    unittest.main()
