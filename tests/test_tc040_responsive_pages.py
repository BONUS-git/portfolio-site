"""TC-040: 生成した全ページの viewport・本文へ・aria-current・3 段の幅の区切り・390px で 1 列の定義。
生成した出力を一時の場所に写して壊す。"""
import shutil
import tempfile
import unittest
from pathlib import Path

from tests import check_design
from tests.support import CONTENT, build_pages

PAGES = [name for _, _, name in check_design.PAGES]


class Tc040ResponsivePages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built, cleanup = build_pages(CONTENT)
        cls.addClassCleanup(cleanup)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dist = Path(tmp.name) / "dist"
        shutil.copytree(self.built, self.dist)

    def _edit(self, name, old, new):
        path = self.dist / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def test_tc040_generated_pages_pass(self):
        self.assertEqual(check_design.check_pages(self.built), [])

    def test_tc040_each_page_needs_viewport(self):
        for name in PAGES:
            with self.subTest(page=name):
                self._edit(name, '<meta name="viewport" content="width=device-width, initial-scale=1">', "")
                self.assertEqual(check_design.check_pages(self.dist), [f"TC-040: dist/{name}: viewport の meta がない"])
                shutil.copy(self.built / name, self.dist / name)

    def test_tc040_skip_link_and_target_are_needed(self):
        self._edit("index.html", '<a class="skip" href="#main">本文へ</a>', "")
        self.assertEqual(check_design.check_pages(self.dist), ["TC-040: dist/index.html: 本文への飛び先のリンクがない"])
        shutil.copy(self.built / "index.html", self.dist / "index.html")
        self._edit("index.html", 'id="main"', 'id="body"')
        self.assertEqual(check_design.check_pages(self.dist), ["TC-040: dist/index.html: 本文への飛び先がない"])

    def test_tc040_aria_current_is_needed_and_points_to_itself(self):
        self.assertIn('<a href="metrics.html" aria-current="page">', (self.dist / "metrics.html").read_text(encoding="utf-8"))
        self._edit("metrics.html", ' aria-current="page"', "")
        self.assertEqual(check_design.check_pages(self.dist), ["TC-040: dist/metrics.html: aria-current がない"])
        shutil.copy(self.built / "metrics.html", self.dist / "metrics.html")
        self._edit("metrics.html", '<a href="metrics.html" aria-current="page">', '<a href="index.html" aria-current="page">')
        self.assertEqual(check_design.check_pages(self.dist), ["TC-040: dist/metrics.html: aria-current が別のページを指す"])

    def test_tc040_missing_page_fails(self):
        (self.dist / "developer.html").unlink()
        self.assertEqual(check_design.check_pages(self.dist), ["TC-040: dist/developer.html: ファイルがない"])

    def test_tc040_width_breakpoints_must_be_exactly_two(self):
        css = self.dist / "style.css"
        text = css.read_text(encoding="utf-8")
        self.assertIn("@media (max-width: 639px) {", text)
        bad = "dist/style.css: 幅の区切りが 1079px と 639px の 2 つでない"
        css.write_text(text.replace("@media (max-width: 639px) {", "@media (min-width: 639px) {"), encoding="utf-8")
        self.assertEqual(check_design.check_pages(self.dist), [f"TC-040: {bad}"])
        css.write_text(text + "\n@media (max-width: 479px) {\n  .main { padding: 0; }\n}\n", encoding="utf-8")
        self.assertEqual(check_design.check_pages(self.dist), [f"TC-040: {bad}"])

    def test_tc040_one_column_rules_are_needed(self):
        css = self.dist / "style.css"
        text = css.read_text(encoding="utf-8")
        cases = (
            (".dash { grid-template-columns: minmax(0, 1fr); }", ".dash { grid-template-columns: repeat(6, 1fr); }",
             "639px 以下で .dash が 1 列の規則がない"),
            (".features, .bound, .two { grid-template-columns: minmax(0, 1fr); }", ".features, .bound, .two { gap: 0; }",
             "639px 以下で特徴・境界・2 段が 1 列の規則がない"),
            (".side { display: none; }", ".side { display: block; }", "1079px 以下でサイドナビを隠す規則がない"),
        )
        for old, new, item in cases:
            with self.subTest(item=item):
                self.assertIn(old, text)
                css.write_text(text.replace(old, new), encoding="utf-8")
                self.assertEqual(check_design.check_pages(self.dist), [f"TC-040: dist/style.css: {item}"])


if __name__ == "__main__":
    unittest.main()
