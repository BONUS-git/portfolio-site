import html
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, SAMPLE, build_pages, dump, load, run_build, run_dist, run_verify, temp_content

TRICKY = 'A < B & "C"'
ESCAPED = "A &lt; B &amp; &quot;C&quot;"
SECTION_LINKS = ("development.html", "metrics.html", "architecture.html", "developer.html", "updates.html")


class Tc020Overview(unittest.TestCase):
    def test_tc020_overview_shows_summary_status_features_highlights_and_links(self):
        # 公開前検証 → ページの生成 → ビルドの結果の検査の一続き
        self.assertEqual(run_verify(CONTENT), (0, ""))
        out, cleanup = build_pages(CONTENT)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))
        page = (out / "index.html").read_text(encoding="utf-8")
        ov = load(CONTENT / "overview.json")
        self.assertIn(f"<h1>{html.escape(ov['title'])}</h1>", page)
        self.assertIn(html.escape(ov["tagline"]), page)
        # 稼働と開発の状況
        self.assertIn(html.escape(ov["status"]["state"]), page)
        for fact in ov["status"]["facts"]:
            self.assertIn(f"<dt>{html.escape(fact['label'])}</dt><dd>{html.escape(fact['value'])}</dd>", page)
        # 主な特徴
        for f in ov["features"]:
            self.assertIn(f"<h3>{html.escape(f['title'])}</h3><p>{html.escape(f['text'])}</p>", page)
        # 主要メトリクスの抜粋
        for mid in ov["metric_highlights"]:
            self.assertIn(f'data-metric="{mid}"', page)
        # 各セクションへの導線（Development・Metrics・Architecture・Developer・更新履歴）
        for href in SECTION_LINKS:
            self.assertIn(f'<li><a href="{href}"><strong>', page)
        # Developer の入口は developer.json の名前
        self.assertIn(html.escape(load(CONTENT / "developer.json")["name"]), page)
        # 殻: 本文へのリンク・ナビの現在地・生成物の css
        self.assertIn('<main id="main"', page)
        self.assertIn('<a href="index.html" aria-current="page">Overview</a>', page)
        self.assertTrue((out / "style.css").is_file())

    def test_tc020_fixture_concept_markdown_becomes_html(self):
        out, cleanup = build_pages(SAMPLE)
        self.addCleanup(cleanup)
        page = (out / "index.html").read_text(encoding="utf-8")
        self.assertIn("<strong>役割</strong>", page)
        self.assertIn("<li>", page)

    def test_tc020_values_with_markup_characters_are_escaped(self):
        d, cleanup_c = temp_content()
        self.addCleanup(cleanup_c)
        p = d / "overview.json"
        v = load(p)
        v["title"] = TRICKY
        v["tagline"] = TRICKY
        v["status"]["facts"][0]["value"] = TRICKY
        v["features"][0]["title"] = TRICKY
        v["features"][0]["text"] = TRICKY
        dump(p, v)
        self.assertEqual(run_verify(d), (0, ""))
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))
        page = (out / "index.html").read_text(encoding="utf-8")
        self.assertIn(ESCAPED, page)
        self.assertNotIn(TRICKY, page)
        self.assertNotIn("<B", page)
        self.assertGreaterEqual(page.count(ESCAPED), 5)

    def test_tc020_raw_html_in_concept_text_is_escaped(self):
        d, cleanup_c = temp_content()
        self.addCleanup(cleanup_c)
        p = d / "text" / "overview-concept.md"
        p.write_text(p.read_text(encoding="utf-8") + "\n<script>fake()</script> と **強い**\n", encoding="utf-8")
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        page = (out / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("<script>", page)
        self.assertIn("&lt;script&gt;fake()&lt;/script&gt;", page)

    def test_tc020_unsafe_link_in_concept_text_fails_the_build(self):
        d, cleanup_c = temp_content()
        self.addCleanup(cleanup_c)
        p = d / "text" / "overview-concept.md"
        p.write_text(p.read_text(encoding="utf-8") + "\n[x](javascript:fake)\n", encoding="utf-8")
        tmp = Path(tempfile.mkdtemp(prefix="ps073-"))
        self.addCleanup(lambda: shutil.rmtree(tmp, ignore_errors=True))
        code, err = run_build(d, tmp / "dist")
        self.assertEqual(code, 1)
        self.assertEqual(err.splitlines(), [f"{d / 'overview.json'}: $.concept_text: 生成"])
        self.assertNotIn("javascript", err)
        self.assertFalse((tmp / "dist").exists())


if __name__ == "__main__":
    unittest.main()
