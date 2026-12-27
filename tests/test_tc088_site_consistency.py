"""TC-088: 全ページが同じ `style.css`・同じナビ・同じ「最近の更新」の帯を持つ（dist の検査。FR-053・REQ-147）。
生成したページを一時の場所に写して 1 ページずつ書き換える。失敗の出力はページの行だけで、中身を出さない。"""
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, build_pages, run_dist

MARKER = "FAKE-PAGE-MARKER"
LINE = re.compile(r"^.+: \$: dist$")
PAGES = ("index.html", "architecture.html", "development.html", "metrics.html", "developer.html", "updates.html")
SHEET = '<link rel="stylesheet" href="style.css">'


class Tc088SiteConsistency(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built, cleanup = build_pages(CONTENT)
        cls.addClassCleanup(cleanup)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dist = Path(tmp.name) / "dist"
        shutil.copytree(self.built, self.dist)

    def _edit(self, page, old, new, count=1):
        p = self.dist / page
        text = p.read_text(encoding="utf-8")
        self.assertIn(old, text)
        p.write_text(text.replace(old, new, count), encoding="utf-8")

    def _expect(self, page):
        code, err = run_dist(self.dist)
        self.assertEqual(code, 1)
        self.assertEqual(err.strip().splitlines(), [f"{self.dist / page}: $: dist"])
        self.assertRegex(err.strip(), LINE)
        self.assertNotIn(MARKER, err)

    def test_tc088_real_build_passes_and_is_shared(self):
        self.assertEqual(run_dist(self.dist), (0, ""))
        for page in PAGES:
            text = (self.dist / page).read_text(encoding="utf-8")
            self.assertEqual(text.count('rel="stylesheet"'), 1, page)
            self.assertIn(SHEET, text, page)
            self.assertNotIn("<style", text, page)
            self.assertIn("最近の更新", text, page)

    def test_tc088_other_stylesheet_fails(self):
        (self.dist / "other.css").write_text("a { color: var(--text); }\n", encoding="utf-8")
        self._edit("metrics.html", SHEET, '<link rel="stylesheet" href="other.css">')
        self._expect("metrics.html")

    def test_tc088_two_stylesheets_fail(self):
        self._edit("developer.html", SHEET, SHEET + SHEET)
        self._expect("developer.html")

    def test_tc088_nav_swap_fails(self):
        p = self.dist / "updates.html"
        text = p.read_text(encoding="utf-8")
        items = re.findall(r"<li>.*?</li>", text)
        self.assertGreaterEqual(len(items), 2)
        text = text.replace(items[0], MARKER, 2).replace(items[1], items[0]).replace(MARKER, items[1])
        p.write_text(text, encoding="utf-8")
        self._expect("updates.html")

    def test_tc088_missing_band_fails(self):
        p = self.dist / "architecture.html"
        text = p.read_text(encoding="utf-8")
        text = re.sub(r'<aside class="rail rail-bottom".*?</aside>', "", text, flags=re.S)
        text = re.sub(r'<section class="rail".*?</section>', "", text, flags=re.S)
        p.write_text(text, encoding="utf-8")
        self._expect("architecture.html")

    def test_tc088_changed_band_item_fails(self):
        p = self.dist / "development.html"
        text = p.read_text(encoding="utf-8")
        m = re.search(r'<ol class="rail-list">.*?<li[^>]*>(.*?)</li>', text, flags=re.S)
        self.assertTrue(m)
        p.write_text(text.replace(m.group(1), MARKER, 1), encoding="utf-8")
        self._expect("development.html")

    def test_tc088_style_element_fails(self):
        self._edit("index.html", "</head>", "<style>a { color: var(--text); }</style></head>")
        self._expect("index.html")


if __name__ == "__main__":
    unittest.main()
