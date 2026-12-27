"""TC-089: 技術・AI・自律性の 4 つの表現（背景の画像・構成図・「いまの動き」のタイムライン・稼働中の点）が
ビルドの結果にそろう（`--dist` の検査。FR-054・REQ-145）。生成したページを一時の場所に写して 1 つずつ欠く。
失敗の出力はファイルの行だけで、中身を出さない。"""
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, build_pages, dump, load, run_dist, temp_content

LINE = re.compile(r"^.+: \$: dist$")


class Tc089ExpressionParts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built, cleanup = build_pages(CONTENT)
        cls.addClassCleanup(cleanup)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dist = Path(tmp.name) / "dist"
        shutil.copytree(self.built, self.dist)

    def _sub(self, page, pattern, repl="", count=1):
        p = self.dist / page
        text = p.read_text(encoding="utf-8")
        new, n = re.subn(pattern, repl, text, count=count, flags=re.S)
        self.assertGreaterEqual(n, 1, pattern)
        p.write_text(new, encoding="utf-8")

    def _expect(self, name, dist=None):
        dist = dist or self.dist
        code, err = run_dist(dist)
        self.assertEqual(code, 1)
        self.assertEqual(err.strip().splitlines(), [f"{dist / name}: $: dist"])
        self.assertRegex(err.strip(), LINE)

    def test_tc089_real_build_passes_and_has_four_parts(self):
        self.assertEqual(run_dist(self.dist), (0, ""))
        index = (self.dist / "index.html").read_text(encoding="utf-8")
        self.assertIn('class="pulse"', index)
        self.assertIn("いまの動き", index)
        self.assertIn('class="timeline"', index)
        arch = (self.dist / "architecture.html").read_text(encoding="utf-8")
        self.assertIn("arch-wide", arch)
        self.assertIn("arch-narrow", arch)
        self.assertIn('url("background.jpg")', (self.dist / "style.css").read_text(encoding="utf-8"))
        self.assertTrue((self.dist / "background.jpg").is_file())

    def test_tc089_no_diagram_fails(self):
        self._sub("architecture.html", r'<figure class="diagram">.*?</figure>')
        self._expect("architecture.html")

    def test_tc089_no_wide_svg_fails(self):
        self._sub("architecture.html", r'<svg class="arch arch-wide".*?</svg>')
        self._expect("architecture.html")

    def test_tc089_no_narrow_svg_fails(self):
        self._sub("architecture.html", r'<svg class="arch arch-narrow".*?</svg>')
        self._expect("architecture.html")

    def test_tc089_no_boxes_in_diagram_fails(self):
        self._sub("architecture.html", r'<rect class="box"', '<rect class="plain"', count=0)
        self._expect("architecture.html")

    def test_tc089_no_pulse_in_main_fails(self):
        # 稼働中の点は本文（<main>）の中にも要る。サイドバーの点だけでは足りない
        p = self.dist / "index.html"
        text = p.read_text(encoding="utf-8")
        main_start, main_end = text.index("<main"), text.index("</main>")
        inside = text[main_start:main_end].replace('<span class="pulse" aria-hidden="true"></span> ', "")
        text = text[:main_start] + inside + text[main_end:]
        p.write_text(text, encoding="utf-8")
        self.assertNotIn('class="pulse"', inside)
        self.assertIn('class="pulse"', text[:main_start])
        self._expect("index.html")

    def test_tc089_no_motion_section_fails(self):
        self._sub("index.html", r'<section aria-labelledby="h-motion">.*?</section>')
        self._expect("index.html")

    def test_tc089_motion_without_timeline_or_empty_fails(self):
        self._sub("index.html", r'<ol class="timeline">.*?</ol>')
        self._expect("index.html")

    def test_tc089_no_background_reference_fails(self):
        p = self.dist / "style.css"
        text = p.read_text(encoding="utf-8")
        self.assertIn('url("background.jpg")', text)
        p.write_text(text.replace('url("background.jpg")', "none"), encoding="utf-8")
        self._expect("style.css")

    def test_tc089_missing_background_file_fails(self):
        (self.dist / "background.jpg").unlink()
        code, err = run_dist(self.dist)
        self.assertEqual(code, 1)
        self.assertIn(f"{self.dist / 'background.jpg'}: $: dist", err.splitlines())

    def test_tc089_empty_history_still_passes(self):
        content, cleanup = temp_content()
        self.addCleanup(cleanup)
        path = content / "development.json"
        data = load(path)
        data["history"] = []
        dump(path, data)
        built, cleanup_build = build_pages(content)
        self.addCleanup(cleanup_build)
        self.assertIn("公開できる開発の履歴は、まだありません。", (built / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(run_dist(built), (0, ""))


if __name__ == "__main__":
    unittest.main()
