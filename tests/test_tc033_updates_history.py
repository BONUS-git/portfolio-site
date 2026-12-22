import ast
import re
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT, build_pages, dump, load, run_build, run_dist, run_verify, temp_content

PAGES = ("index.html", "architecture.html", "development.html", "metrics.html", "developer.html", "updates.html")
TRICKY = 'A < B & "C"'


def rec(day, hour=9, section="overview", summary=None, minute=0):
    return {"at": f"2026-02-{day:02d}T{hour:02d}:{minute:02d}:00+09:00", "section": section,
            "summary": summary or f"架空の更新 {day}-{hour}", "verification": "passed"}


class Tc033UpdatesHistory(unittest.TestCase):
    def _content(self, records):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        dump(d / "updates.json", records)
        return d

    def _pages(self, records):
        d = self._content(records)
        self.assertEqual(run_verify(d), (0, ""))
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))
        return {n: (out / n).read_text(encoding="utf-8") for n in PAGES}

    @staticmethod
    def _rails(page):
        return re.findall(r'<ol class="rail-list">(.*?)</ol>', page, re.S)

    def test_tc033_seven_records_newest_first_with_recent_five_everywhere(self):
        shuffled = [rec(3), rec(7), rec(1), rec(6), rec(2), rec(5), rec(4)]
        pages = self._pages(shuffled)
        newest = rec(7)
        for name, page in pages.items():
            rails = self._rails(page)
            self.assertEqual(len(rails), 2, name)  # 左と本文の下
            for r in rails:
                self.assertEqual(re.findall(r'<time datetime="([^"]+)">', r),
                                 [rec(d)["at"] for d in (7, 6, 5, 4, 3)], name)
            self.assertEqual(page.count('<p class="rail-last">最終更新 <time datetime="%s">2026-02-07 09:00</time></p>'
                                        % newest["at"]), 2, name)
            self.assertIn('最終更新 <time datetime="%s">2026-02-07 09:00</time>（JST）・公開前検証' % newest["at"], page)
        up = pages["updates.html"]
        items = re.findall(r'<ol class="ulist">(.*?)</ol>', up, re.S)
        self.assertEqual(len(items), 1)
        self.assertEqual(re.findall(r'<li><time datetime="([^"]+)">', items[0]), [rec(d)["at"] for d in (7, 6, 5, 4, 3, 2, 1)])
        self.assertIn('<p class="last">最終更新 <strong><time datetime="%s">2026-02-07 09:00</time></strong>（JST）</p>'
                      % newest["at"], up)
        self.assertIn('<a href="updates.html" aria-current="page">更新履歴</a>', up)
        self.assertIn('<div><dt>最終更新</dt><dd><time datetime="%s">2026-02-07 09:00</time></dd></div>' % newest["at"],
                      pages["index.html"])

    def test_tc033_fewer_than_five_and_exactly_three(self):
        pages = self._pages([rec(2, section="metrics"), rec(1, section="developer"), rec(3, section="architecture")])
        for name, page in pages.items():
            for r in self._rails(page):
                self.assertEqual(r.count("<li>"), 3, name)
        rail = self._rails(pages["metrics.html"])[0]
        self.assertIn('<a href="architecture.html">Architecture</a>', rail)
        self.assertIn('<a href="developer.html">Developer</a>', rail)
        self.assertIn('<a href="metrics.html">Metrics</a>', rail)

    def test_tc033_zero_records_shows_none_and_no_list(self):
        pages = self._pages([])
        for name, page in pages.items():
            self.assertNotIn('<ol class="rail-list">', page, name)
            self.assertNotIn('<ol class="ulist">', page, name)
            self.assertIn('<p class="rail-last">最終更新 まだありません</p>', page, name)
            self.assertIn("まだ更新はありません。", page, name)
            self.assertNotIn("（JST）・公開前検証", page, name)
            self.assertIn("<footer class=\"foot\"><p>公開前検証を通ったデータだけ", page, name)
        self.assertIn("<p class=\"last\">最終更新 <strong>まだありません</strong>（JST）</p>", pages["updates.html"])

    def test_tc033_same_at_later_record_first(self):
        a = rec(5, summary="先の記録")
        b = rec(5, summary="後の記録")
        pages = self._pages([a, b, rec(4)])
        items = re.findall(r'<p class="u-sum">(.*?)</p>', pages["updates.html"])
        self.assertEqual(items[:2], ["後の記録", "先の記録"])

    def test_tc033_same_input_same_bytes_and_no_clock(self):
        d = self._content([rec(2), rec(1)])
        outs = []
        for _ in range(2):
            out, cleanup = build_pages(d)
            self.addCleanup(cleanup)
            outs.append({p.name: p.read_bytes() for p in out.iterdir()})
        self.assertEqual(outs[0], outs[1])

    def test_tc033_build_code_imports_no_clock_module(self):
        # 構文木で import を見る（文字列の有無ではなく）。時刻を扱うモジュールを生成のコードは読み込まない
        clock = {"time", "datetime", "calendar", "locale"}
        for path in (ROOT / "tools" / "build").glob("*.py"):
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                if isinstance(node, ast.Import):
                    mods = {a.name.split(".")[0] for a in node.names}
                elif isinstance(node, ast.ImportFrom):
                    mods = {(node.module or "").split(".")[0]}
                else:
                    continue
                self.assertFalse(mods & clock, f"{path.name}: {sorted(mods & clock)}")

    def test_tc033_values_are_escaped(self):
        pages = self._pages([rec(1, summary=TRICKY)])
        for name, page in pages.items():
            self.assertNotIn(TRICKY, page, name)
            self.assertIn("A &lt; B &amp; &quot;C&quot;", page, name)

    def test_tc033_dist_check_fails_without_updates_page(self):
        d = self._content([rec(1)])
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        (out / "updates.html").unlink()
        code, err = run_dist(out)
        self.assertEqual(code, 1)
        self.assertIn("updates.html: $: dist", err)

    def test_tc033_sample_content_links_resolve_to_built_pages(self):
        pages = self._pages(load(ROOT / "content" / "updates.json"))
        for page in pages.values():
            for href in re.findall(r'href="([a-z]+\.html)"', page):
                self.assertIn(href, pages)

    def test_tc033_section_outside_schema_enum_fails_generation(self):
        # 生成が受け付ける section は schema の enum と同じ（index・updates は断る）
        for bad in ("index", "updates"):
            d = self._content([rec(1, section=bad)])
            with tempfile.TemporaryDirectory() as tmp:
                code, err = run_build(d, Path(tmp) / "dist")
            self.assertEqual(code, 1, bad)
            self.assertIn("updates.json: $[0].section", err)


if __name__ == "__main__":
    unittest.main()
