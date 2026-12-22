"""テンプレートの値のエスケープと Markdown の変換（部品。TC-057。.ai/security.md S-13）。"""
import tempfile
import unittest
from pathlib import Path

from tools.build.markdown import MarkdownError, to_html
from tools.build.render import BuildError, Markup, escape, render, render_file

TRICKY = 'A < B & "C" \'D\''


class Tc057Render(unittest.TestCase):
    def test_tc057_render_escapes_plain_values(self):
        out = render("<p>$v</p><a href=\"$v\">x</a>", v=TRICKY)
        self.assertNotIn("<B", out)
        self.assertNotIn('"C"', out)
        self.assertIn("A &lt; B &amp; &quot;C&quot; &#x27;D&#x27;", out)

    def test_tc057_render_does_not_escape_markup(self):
        self.assertEqual(render("<ul>$items</ul>", items=Markup("<li>x</li>")), "<ul><li>x</li></ul>")

    def test_tc057_numbers_and_none_are_converted_then_escaped(self):
        self.assertEqual(render("$a $b", a=12, b=None), "12 None")

    def test_tc057_missing_value_is_key_error(self):
        with self.assertRaises(KeyError):
            render("$present $fake_missing", present="x")

    def test_tc057_render_file_turns_missing_value_and_missing_file_into_build_error(self):
        with tempfile.TemporaryDirectory(prefix="ps073-") as d:
            p = Path(d) / "t.html"
            p.write_text("$fake_missing", encoding="utf-8")
            for path in (p, Path(d) / "fake-missing.html"):
                with self.subTest(path=path.name):
                    with self.assertRaises(BuildError) as cm:
                        render_file(path, "templates/t.html")
                    self.assertEqual(str(cm.exception), "templates/t.html: $: 生成")
                    self.assertNotIn(d, str(cm.exception))

    def test_tc057_escape_leaves_markup_alone(self):
        self.assertEqual(escape(Markup("<b>")), "<b>")
        self.assertEqual(escape("<b>"), "&lt;b&gt;")


class Tc057Markdown(unittest.TestCase):
    def test_tc057_headings_paragraphs_lists_emphasis_links(self):
        text = "# 題\n\n本文の **強調** と [表](metrics.html#top) と [外](https://example.invalid/a?b=1)。\n続き\n\n- 一\n- 二\n\n## 小\n### 更に小\n"
        out = to_html(text)
        self.assertIsInstance(out, Markup)
        self.assertIn("<h2>題</h2>", out)
        self.assertIn("<h3>小</h3>", out)
        self.assertIn("<h4>更に小</h4>", out)
        self.assertIn("<p>本文の <strong>強調</strong> と", out)
        self.assertIn('<a href="metrics.html#top">表</a>', out)
        self.assertIn('<a href="https://example.invalid/a?b=1">外</a>', out)
        self.assertIn("。 続き</p>", out)
        self.assertIn("<ul>\n<li>一</li>\n<li>二</li>\n</ul>", out)

    def test_tc057_raw_html_is_escaped(self):
        out = to_html('<script>fake()</script> と <img src=x onerror=fake()> と **<b>**')
        self.assertNotIn("<script>", out)
        self.assertNotIn("<img", out)
        self.assertIn("&lt;script&gt;", out)
        self.assertIn("<strong>&lt;b&gt;</strong>", out)

    def test_tc057_link_text_and_url_are_escaped(self):
        out = to_html("[<i>](https://example.invalid/a)")
        self.assertIn("&lt;i&gt;", out)
        self.assertNotIn("<i>", out)
        # 引用符を含む URL は通らない
        with self.assertRaises(MarkdownError):
            to_html('[x](https://example.invalid/"onmouseover=fake)')
        out = to_html("[x](https://example.invalid/a?x=1&y=2)")
        self.assertIn('href="https://example.invalid/a?x=1&amp;y=2"', out)

    def test_tc057_unsafe_links_are_refused(self):
        for bad in ("javascript:fake", "http://example.invalid/", "//example.invalid/", "/", "/abs.html",
                    "../up.html", "a/../b.html", "data:text/html,x", "file:fake", "HTTPS://example.invalid/",
                    "https://", "mailto:fake", "javascript:fake(1)", "javascript:fake( 1 )",
                    "https://example.invalid/a b", "https://example.invalid/a(b)", "javascript:fake(1)(2)"):
            with self.subTest(bad=bad):
                with self.assertRaises(MarkdownError) as cm:
                    to_html(f"[x]({bad})")
                self.assertNotIn(bad, str(cm.exception))

    def test_tc057_same_site_relative_links_pass(self):
        for ok in ("index.html", "metrics.html#p-1", "a/b.html"):
            with self.subTest(ok=ok):
                self.assertIn(f'<a href="{ok}">x</a>', to_html(f"[x]({ok})"))


if __name__ == "__main__":
    unittest.main()
