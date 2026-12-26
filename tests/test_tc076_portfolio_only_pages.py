"""TC-076: ページは 6 つだけで、ナビゲーションは全ページ同じ 6 項目。`<form`・`<input`・`<script` を足すと `dist` が失敗する。
失敗の出力はファイルの行だけで、ページの中身を出さない。"""
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, build_pages, run_dist

PAGES = ("index.html", "architecture.html", "development.html", "metrics.html", "developer.html", "updates.html")
MARKER = "FAKE-PAGE-MARKER"
LINE = re.compile(r"^.+: \$: dist$")


class Tc076PortfolioOnlyPages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built, cleanup = build_pages(CONTENT)
        cls.addClassCleanup(cleanup)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dist = Path(tmp.name) / "dist"
        shutil.copytree(self.built, self.dist)

    def _text(self, name):
        return (self.dist / name).read_text(encoding="utf-8")

    def _write(self, name, text):
        (self.dist / name).write_text(text, encoding="utf-8")

    def _fails_only(self, name):
        code, err = run_dist(self.dist)
        self.assertEqual(code, 1)
        self.assertEqual(err.strip().splitlines(), [f"{self.dist / name}: $: dist"])
        self.assertNotIn(MARKER, err)
        for line in err.strip().splitlines():
            self.assertRegex(line, LINE)

    def test_tc076_sample_has_six_pages_and_the_same_six_nav_items(self):
        self.assertEqual(run_dist(self.dist), (0, ""))
        self.assertEqual(sorted(p.name for p in self.dist.rglob("*.html")), sorted(PAGES))
        seen = set()
        for name in PAGES:
            navs = re.findall(r"<nav\b.*?</nav>", self._text(name), re.S)
            self.assertGreaterEqual(len(navs), 1)
            for nav in navs:
                items = re.findall(r'<li><a href="([^"]*)"[^>]*>([^<]*)</a></li>', nav)
                self.assertEqual([h for h, _ in items], list(PAGES))
                seen.add(tuple(items))
        self.assertEqual(len(seen), 1)

    def test_tc076_extra_page_fails(self):
        (self.dist / "blog.html").write_text(self._text("index.html"), encoding="utf-8")
        self._fails_only("blog.html")

    def test_tc076_extra_page_in_subfolder_fails(self):
        (self.dist / "posts").mkdir()
        (self.dist / "posts" / "a.html").write_text("<p>a</p>", encoding="utf-8")
        self._fails_only("posts/a.html")

    def test_tc076_nav_missing_item_fails(self):
        self._write("metrics.html", re.sub(r'<li><a href="updates\.html"[^>]*>[^<]*</a></li>\n?', "", self._text("metrics.html")))
        self._fails_only("metrics.html")

    def test_tc076_nav_extra_item_fails(self):
        text = self._text("metrics.html").replace("</ul></nav>", '<li><a href="extra.html">Extra</a></li></ul></nav>')
        self._write("metrics.html", text)
        self._fails_only("metrics.html")

    def test_tc076_nav_changed_label_fails(self):
        text = re.sub(r'(<li><a href="metrics\.html"[^>]*>)[^<]*(</a></li>)', r"\1ZZ\2", self._text("updates.html"))
        self._write("updates.html", text)
        self._fails_only("updates.html")

    def test_tc076_page_without_nav_fails(self):
        text = re.sub(r"<nav\b.*?</nav>", "", self._text("updates.html"), flags=re.S)
        self._write("updates.html", text)
        self._fails_only("updates.html")

    def test_tc076_form_input_script_fail_without_printing_content(self):
        for fragment in (f"<form><p>{MARKER}</p></form>", f'<input name="{MARKER}">', f"<script>{MARKER}</script>"):
            with self.subTest(fragment=fragment):
                self._write("metrics.html", self._text("metrics.html").replace("</main>", fragment + "</main>", 1))
                self._fails_only("metrics.html")
                shutil.copy(self.built / "metrics.html", self.dist / "metrics.html")


if __name__ == "__main__":
    unittest.main()
