import re
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, TempBuildTree, build_pages, dump, load, run_build, temp_content

CARD = re.compile(r'<li class="mcard" data-metric="development-cost">(.*?)</li>', re.DOTALL)
TILE = re.compile(r'<li class="tile" data-metric="development-cost">(.*?)</li>', re.DOTALL)
DETAILS = re.compile(r"<details>.*?</details>", re.DOTALL)
MONEY = ("円", "¥", "￥", "$", "USD", "ドル")
_UNSET = object()


def text(fragment):
    return re.sub(r"<[^>]+>", " ", fragment)


def set_cost(content_dir, measurement, value=_UNSET, unit=_UNSET, **extra):
    """一時の content の開発コストを、架空の値に差し替える。添字は ID で引く。"""
    p = Path(content_dir) / "metrics.json"
    v = load(p)
    idx = next(i for i, m in enumerate(v["metrics"]) if m["id"] == "development-cost")
    m = v["metrics"][idx]
    m["measurement"] = measurement
    m["period"] = "架空の期間: 月ごとの合計"
    m["source"] = "請求の記録（架空）"
    for key, val in (("value", value), ("unit", unit)):
        if val is not _UNSET:
            m[key] = val
    m.update(extra)
    dump(p, v)
    return idx


class Tc028DevelopmentCost(unittest.TestCase):
    def amount_pages(self, measurement, value):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        set_cost(d, measurement, value, "円")
        out, cleanup2 = build_pages(d)
        self.addCleanup(cleanup2)
        return out

    def test_tc028_measured_and_estimated_show_amount_in_metrics_and_overview(self):
        for measurement, value, label, cls in (("estimated", 123400, "推定", "cat-e"), ("measured", 0, "実測", "cat-m")):
            with self.subTest(measurement=measurement):
                out = self.amount_pages(measurement, value)
                metrics = (out / "metrics.html").read_text(encoding="utf-8")
                card = CARD.search(metrics).group(1)
                self.assertIn(f'<p class="mval">{value}<small>円</small></p>', card)
                self.assertIn(f'class="cat {cls}">{label}</span>', card)
                self.assertIn("月ごとの合計", card)
                details = DETAILS.search(card).group(0)
                self.assertIn("AI の利用料", details)
                self.assertIn("ホスティング", details)
                self.assertIn("ドメイン", details)
                self.assertIn("請求の記録", details)
                self.assertNotIn('<figure class="chart" data-metric="development-cost"', metrics)
                self.assertNotIn("開発コスト（架空）は未計測です", metrics)
                tile = TILE.search((out / "index.html").read_text(encoding="utf-8")).group(1)
                self.assertIn(f"{value}<small>円</small>", tile)
                self.assertIn(f'class="cat {cls}">{label}</span>', tile)

    def test_tc028_not_measured_shows_note_instead_of_amount(self):
        out, cleanup = build_pages(CONTENT)
        self.addCleanup(cleanup)
        cost = next(m for m in load(CONTENT / "metrics.json")["metrics"] if m["id"] == "development-cost")
        for name, pattern in (("metrics.html", CARD), ("index.html", TILE)):
            with self.subTest(page=name):
                body = pattern.search((out / name).read_text(encoding="utf-8")).group(1)
                self.assertIn("未計測", body)
                self.assertIn(cost["note"], body)
                self.assertIn('class="cat cat-n">未計測</span>', body)
                self.assertNotIn("<small>", body)
                shown = text(DETAILS.sub(" ", body))
                self.assertIsNone(re.search(r"\d", shown), shown)
                for word in MONEY:
                    self.assertNotIn(word, shown)
                if name == "metrics.html":
                    self.assertIn("AI の利用料", DETAILS.search(body).group(0))

    def test_tc028_generator_refuses_bad_cost_with_field_path_only(self):
        trend = [{"label": "fake-a", "value": 1}, {"label": "fake-b", "value": 2}]
        cases = (
            ("estimated", 987650, "円", {}, "value"),
            ("estimated", -987600, "円", {}, "value"),
            ("estimated", 9876.5, "円", {}, "value"),
            ("estimated", _UNSET, "円", {}, "value"),
            ("estimated", 987600, "回", {}, "unit"),
            ("estimated", 987600, _UNSET, {}, "unit"),
            ("estimated", 987600, "円", {"trend": trend}, "trend"),
            ("manual", 987600, "円", {}, "measurement"),
            ("in-progress", _UNSET, _UNSET, {}, "measurement"),
        )
        for measurement, value, unit, extra, key in cases:
            with self.subTest(measurement=measurement, value=value, unit=unit, key=key):
                d, cleanup = temp_content()
                self.addCleanup(cleanup)
                idx = set_cost(d, measurement, value, unit, **extra)
                tmp = Path(tempfile.mkdtemp(prefix="ps133-"))
                self.addCleanup(lambda t=tmp: shutil.rmtree(t, ignore_errors=True))
                code, err = run_build(d, tmp / "dist")
                self.assertEqual(code, 1, err)
                self.assertEqual(err.splitlines(), [f"{d / 'metrics.json'}: $.metrics[{idx}].{key}: 生成"])
                self.assertFalse((tmp / "dist").exists())

    def test_tc028_build_script_refuses_bad_cost_and_leaves_no_dist(self):
        tree = TempBuildTree()
        self.addCleanup(tree.cleanup)
        idx = set_cost(tree.root / "content", "estimated", 987650, "円")
        code, err = tree.build()
        self.assertNotEqual(code, 0, err)
        self.assertFalse((tree.root / "dist").exists())
        self.assertIn(f"metrics.json: $.metrics[{idx}].value: 生成", err)
        self.assertNotIn("build: ok", err)
        self.assertNotIn("987650", err)


if __name__ == "__main__":
    unittest.main()
