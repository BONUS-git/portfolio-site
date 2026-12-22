import html
import re
import unittest

from tests.support import CONTENT, build_pages, dump, load, run_dist, run_verify, temp_content
from tools.build import metrics as metrics_page
from tools.build.__main__ import TEMPLATES_DIR

TRICKY = 'A < B & "C"'
ESCAPED = "A &lt; B &amp; &quot;C&quot;"
CARD = re.compile(r'<li class="mcard" data-metric="([^"]+)">(.*?)</li>', re.DOTALL)
TILE = re.compile(r'<li class="tile" data-metric="([^"]+)">(.*?)</li>', re.DOTALL)
SVG = re.compile(r"<svg.*?</svg>", re.DOTALL)
CAT = re.compile(r'<span class="cat (cat-[a-z])">([^<]+)</span>')
CATEGORY_LABELS = {
    "measured": ("実測", "cat-m"), "estimated": ("推定", "cat-e"), "manual": ("手動入力", "cat-h"),
    "not-measured": ("未計測", "cat-n"), "in-progress": ("計測中", "cat-n"),
}


def cards(page):
    return {m.group(1): m.group(2) for m in CARD.finditer(page)}


def tiles(page):
    return {m.group(1): m.group(2) for m in TILE.finditer(page)}


class Tc026MetricsPage(unittest.TestCase):
    def _content(self, edit):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        v = load(d / "metrics.json")
        edit(v)
        dump(d / "metrics.json", v)
        return d

    def _pages(self, d):
        self.assertEqual(run_verify(d), (0, ""))
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))
        return (out / "index.html").read_text(encoding="utf-8"), (out / "metrics.html").read_text(encoding="utf-8")

    def test_tc026_sample_flows_through_verify_build_and_dist_check(self):
        _, page = self._pages(CONTENT)
        self.assertIn("<h1>Metrics</h1>", page)
        self.assertIn('<a href="metrics.html" aria-current="page">Metrics</a>', page)
        self.assertIn(html.escape(load(CONTENT / "overview.json")["status"]["state"]), page)
        # 凡例に 5 つの区分
        for label, _ in CATEGORY_LABELS.values():
            self.assertIn(f">{label}</span>", page.split("<section>")[0])
        ids = [m["id"] for m in load(CONTENT / "metrics.json")["metrics"]]
        self.assertEqual(list(cards(page)), ids)

    def test_tc026_each_metric_shows_definition_method_period_source_and_category(self):
        _, page = self._pages(CONTENT)
        found = cards(page)
        for m in load(CONTENT / "metrics.json")["metrics"]:
            with self.subTest(metric=m["id"]):
                card = found[m["id"]]
                label, css = CATEGORY_LABELS[m["measurement"]]
                self.assertIn(f"<h3>{html.escape(m['label'])}</h3>", card)
                self.assertIn(f'<span class="cat {css}">{label}</span>', card)
                self.assertIn(f"<dt>定義</dt><dd>{html.escape(m['definition'])}</dd>", card)
                self.assertIn(f"<dt>分母と分子</dt><dd>{html.escape(m['method'])}</dd>", card)
                self.assertIn(f'期間 <span class="num">{html.escape(m["period"])}</span>', card)
                self.assertIn(f"<dt>取得元</dt><dd>{html.escape(m['source'])}</dd>", card)
                self.assertIn(f"<dt>注記</dt><dd>{html.escape(m['note'])}</dd>", card)

    def test_tc026_cards_match_overview_tiles(self):
        index, page = self._pages(CONTENT)
        found, shown = cards(page), tiles(index)
        self.assertGreaterEqual(len(shown), 3)
        for mid, tile in shown.items():
            with self.subTest(metric=mid):
                card = found[mid]
                # 値と単位
                tile_value = re.search(r'<span class="val[^"]*">(.*?)</span>', tile).group(1)
                card_value = re.search(r'<p class="mval[^"]*">(.*?)</p>', card).group(1)
                self.assertEqual(tile_value, card_value)
                # 区分の札・注記・期間
                self.assertEqual(CAT.search(tile).groups(), CAT.search(card).groups())
                note = re.findall(r'<span class="small">(.*?)</span>', tile)[-1]
                period = re.findall(r'<span class="small">(.*?)</span>', tile)[0]
                self.assertIn(f"<dd>{note}</dd>", card)
                self.assertIn(f'<span class="num">{period}</span>', card)

    def test_tc026_changing_metrics_json_changes_page_and_tile_together(self):
        def edit(v):
            v["metrics"][0].update(value=55, unit="回", measurement="manual", note="変えた注記（架空）", period="変えた期間（架空）")
        index, page = self._pages(self._content(edit))
        mid = "autonomous-execution-rate"
        for body in (tiles(index)[mid], cards(page)[mid]):
            self.assertIn("55<small>回</small>", body)
            self.assertIn("手動入力", body)
            self.assertIn("変えた注記（架空）", body)
            self.assertIn("変えた期間（架空）", body)
            self.assertNotIn("実測", body)

    def test_tc026_values_are_escaped(self):
        def edit(v):
            m = v["metrics"][0]
            for key in ("label", "definition", "method", "period", "source", "note", "unit"):
                m[key] = TRICKY
            m["trend"][0]["label"] = TRICKY
            v["limits"][0] = TRICKY
        _, page = self._pages(self._content(edit))
        self.assertNotIn(TRICKY, page)
        self.assertNotIn("<B", page)
        self.assertGreaterEqual(page.count(ESCAPED), 10)

    def test_tc026_trend_svg_has_no_external_reference(self):
        _, page = self._pages(CONTENT)
        metric = next(m for m in load(CONTENT / "metrics.json")["metrics"] if "trend" in m)
        n = len(metric["trend"])
        found = SVG.findall(page)
        self.assertEqual(len(found), 1)
        svg = found[0]
        self.assertEqual(svg.count('class="dot"'), n)
        self.assertEqual(page.count("<tr><td>"), n)
        self.assertEqual(len(re.findall(r'<polyline class="series" points="([^"]+)"', svg)[0].split()), n)
        for bad in ("href", "src=", "http", "url(", "<script", "xmlns", "<image", "<use", "@import"):
            self.assertNotIn(bad, svg)
        self.assertIn('role="img"', svg)
        self.assertIn(f'<title id="trend-{metric["id"]}-t">', svg)
        # 値は表にもある
        for p in metric["trend"]:
            self.assertIn(f'<td>{html.escape(p["label"])}</td><td class="num">{p["value"]}{html.escape(metric["unit"])}</td>', page)

    def test_tc026_no_trend_and_no_limits_show_empty_text(self):
        def edit(v):
            v["metrics"] = v["metrics"][:3]  # 値のない指標を外す（抜粋の ID は生成の入口では読まない）
            for m in v["metrics"]:
                m.pop("trend", None)
            v.pop("limits", None)
        d = self._content(edit)
        page = metrics_page.build_metrics(d, TEMPLATES_DIR)
        self.assertEqual(page.count('class="small empty"'), 2)  # 推移・制約
        self.assertEqual(SVG.findall(page), [])
        self.assertNotIn('class="limits"', page)
        self.assertEqual(len(cards(page)), 3)

    def test_tc026_huge_trend_values_are_refused_in_one_line_or_render_cleanly(self):
        from tools.build.render import BuildError
        for big in (1e17, 1e20, 1e308):
            def edit(v, big=big):
                m = next(x for x in v["metrics"] if "trend" in x)
                m["trend"] = [{"label": "a", "value": big}, {"label": "b", "value": big}]
            d = self._content(edit)
            try:
                page = metrics_page.build_metrics(d, TEMPLATES_DIR)
            except BuildError as e:
                self.assertIn("$.metrics[", str(e))
                continue
            self.assertNotIn("nan", page)
            self.assertNotIn("inf", page)

    def test_tc026_limits_come_from_data_then_one_sentence_per_valueless_metric(self):
        _, page = self._pages(CONTENT)
        data = load(CONTENT / "metrics.json")
        items = re.findall(r"<li>(.*?)</li>", page.split('<ul class="limits">')[1].split("</ul>")[0], re.DOTALL)
        expected = [html.escape(t) for t in data["limits"]]
        expected += [
            html.escape(f"{m['label']}は{CATEGORY_LABELS[m['measurement']][0]}です。値の代わりに注記だけを載せています。")
            for m in data["metrics"] if m["measurement"] in ("not-measured", "in-progress")
        ]
        self.assertEqual(items, expected)


if __name__ == "__main__":
    unittest.main()
