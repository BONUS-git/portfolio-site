import html
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, build_pages, dump, load, run_build, run_verify, temp_content

TILE = re.compile(r'<li class="tile" data-metric="([^"]+)">(.*?)</li>', re.DOTALL)
CATEGORY_LABELS = {"measured": "実測", "estimated": "推定", "manual": "手動入力", "not-measured": "未計測", "in-progress": "計測中"}


def tiles(page):
    return {m.group(1): m.group(2) for m in TILE.finditer(page)}


class Tc021MetricHighlights(unittest.TestCase):
    def test_tc021_tiles_match_metrics_json_by_id(self):
        out, cleanup = build_pages(CONTENT)
        self.addCleanup(cleanup)
        found = tiles((out / "index.html").read_text(encoding="utf-8"))
        ov = load(CONTENT / "overview.json")
        highlights = ov["metric_highlights"]
        # 状況の指標（status.metrics）→ 抜粋の順で、過不足なし。どれも metrics.json の ID で引く
        self.assertEqual(list(found), ov["status"]["metrics"] + highlights)
        by_id = {m["id"]: m for m in load(CONTENT / "metrics.json")["metrics"]}
        for mid in list(found):
            m, tile = by_id[mid], found[mid]
            with self.subTest(metric=mid):
                self.assertIn(html.escape(m["label"]), tile)
                self.assertIn(html.escape(m["period"]), tile)
                self.assertIn(html.escape(m["note"]), tile)
                self.assertIn(CATEGORY_LABELS[m["measurement"]], tile)
                if m["measurement"] not in ("not-measured", "in-progress"):
                    self.assertIn(f'<span class="val">{m["value"]}<small>{html.escape(m["unit"])}</small></span>', tile)

    def test_tc021_not_measured_shows_label_and_note_without_a_number(self):
        out, cleanup = build_pages(CONTENT)
        self.addCleanup(cleanup)
        tile = tiles((out / "index.html").read_text(encoding="utf-8"))["development-cost"]
        note = html.escape(next(m for m in load(CONTENT / "metrics.json")["metrics"] if m["id"] == "development-cost")["note"])
        self.assertIn('<span class="val val-none">未計測</span>', tile)
        self.assertIn('class="cat cat-n">未計測</span>', tile)
        self.assertIn(note, tile)
        self.assertNotIn("<small>", tile)
        # 表示の文字（タグを除く）に数が出ない
        self.assertIsNone(re.search(r"\d", re.sub(r"<[^>]+>", " ", tile)))

    def test_tc021_changing_metrics_json_changes_the_tile(self):
        d, cleanup_c = temp_content()
        self.addCleanup(cleanup_c)
        p = d / "metrics.json"
        v = load(p)
        first = v["metrics"][0]
        first.update(value=55, unit="回", measurement="manual", note="変えた注記（架空）")
        dump(p, v)
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        tile = tiles((out / "index.html").read_text(encoding="utf-8"))[first["id"]]
        self.assertIn('<span class="val">55<small>回</small></span>', tile)
        self.assertIn("手動入力", tile)
        self.assertIn("変えた注記（架空）", tile)
        self.assertNotIn("実測", tile)

    def test_tc021_unknown_highlight_id_fails_the_build(self):
        d, cleanup_c = temp_content()
        self.addCleanup(cleanup_c)
        p = d / "overview.json"
        v = load(p)
        v["metric_highlights"] = ["fake-unknown-metric"]
        dump(p, v)
        tmp = Path(tempfile.mkdtemp(prefix="ps073-"))
        self.addCleanup(lambda: shutil.rmtree(tmp, ignore_errors=True))
        code, err = run_build(d, tmp / "dist")
        self.assertEqual(code, 1)
        self.assertEqual(err.splitlines(), [f"{p}: $.metric_highlights[0]: 生成"])
        self.assertNotIn("fake-unknown-metric", err)

    def test_tc021_status_metric_is_shown_with_category_and_note(self):
        out, cleanup = build_pages(CONTENT)
        self.addCleanup(cleanup)
        page = (out / "index.html").read_text(encoding="utf-8")
        sid = load(CONTENT / "overview.json")["status"]["metrics"][0]
        m = next(x for x in load(CONTENT / "metrics.json")["metrics"] if x["id"] == sid)
        tile = tiles(page)[sid]
        self.assertIn(CATEGORY_LABELS[m["measurement"]], tile)
        self.assertIn(html.escape(m["note"]), tile)
        self.assertIn(html.escape(m["period"]), tile)

    def test_tc021_status_facts_with_a_number_fail_verification(self):
        d, cleanup_c = temp_content()
        self.addCleanup(cleanup_c)
        p = d / "overview.json"
        v = load(p)
        v["status"]["facts"][0]["value"] = "12 件"
        dump(p, v)
        code, err = run_verify(d)
        self.assertEqual(code, 1)
        self.assertIn("overview.json: $.status.facts[0].value: スキーマ", err)
        # 一時ディレクトリの名前（乱数）に "12" が入ることがあるので、パスを除いて確かめる
        self.assertNotIn("12", err.replace(str(d), ""))

    def test_tc021_unknown_status_metric_id_fails_verification(self):
        d, cleanup_c = temp_content()
        self.addCleanup(cleanup_c)
        p = d / "overview.json"
        v = load(p)
        v["status"]["metrics"] = ["fake-unknown-metric"]
        dump(p, v)
        code, err = run_verify(d)
        self.assertEqual(code, 1)
        self.assertIn("overview.json: $.status.metrics[0]: スキーマ", err)
        self.assertNotIn("fake-unknown-metric", err)


if __name__ == "__main__":
    unittest.main()
