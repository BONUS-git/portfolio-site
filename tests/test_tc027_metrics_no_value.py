import re
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.support import CONTENT, TempBuildTree, build_pages, dump, load, run_build, temp_content

CARD = re.compile(r'<li class="mcard" data-metric="([^"]+)">(.*?)</li>', re.DOTALL)
NO_VALUE = {"development-cost": "未計測", "intervention-density": "計測中"}


class Tc027MetricsNoValue(unittest.TestCase):
    def _tree(self, edit):
        tree = TempBuildTree()
        self.addCleanup(tree.cleanup)
        p = tree.root / "content" / "metrics.json"
        v = load(p)
        edit(v)
        dump(p, v)
        return tree

    def _index(self, mid):
        return [m["id"] for m in load(CONTENT / "metrics.json")["metrics"]].index(mid)

    def test_tc027_not_measured_and_in_progress_show_note_instead_of_value(self):
        out, cleanup = build_pages(CONTENT)
        self.addCleanup(cleanup)
        page = (out / "metrics.html").read_text(encoding="utf-8")
        cards = {m.group(1): m.group(2) for m in CARD.finditer(page)}
        by_id = {m["id"]: m for m in load(CONTENT / "metrics.json")["metrics"]}
        for mid, label in NO_VALUE.items():
            with self.subTest(metric=mid):
                card = cards[mid]
                self.assertIn(f'<p class="mval mval-none">{label}</p>', card)
                self.assertIn(f'<span class="cat cat-n">{label}</span>', card)
                self.assertNotIn("<small>", card)
                self.assertIn(f'<p class="mfrac">{by_id[mid]["note"]}</p>', card)
                # 推移の図・表に出ない
                self.assertEqual(page.count(f'data-metric="{mid}"'), 1)
                # 測定上の制約に、値の代わりに注記だけを載せる旨の文がある
                self.assertIn(f"{by_id[mid]['label']}は{label}です。値の代わりに注記だけを載せています。", page)

    def test_tc027_not_measured_with_value_fails_build_script_and_leaves_no_dist(self):
        tree = self._tree(lambda v: v["metrics"][3].update(value=98765, unit="回", measurement="not-measured"))
        code, err = tree.build()
        self.assertNotEqual(code, 0, err)
        self.assertFalse((tree.root / "dist").exists())
        self.assertIn("metrics.json: $.metrics[3].value: C7", err)
        self.assertNotIn("build: ok", err)
        self.assertNotIn("build: ページの生成", err)
        self.assertNotIn("98765", err)

    def test_tc027_in_progress_with_value_or_trend_fails_build_script(self):
        trend = [{"label": "fake-a", "value": 1}, {"label": "fake-b", "value": 2}]
        for key, value in (("value", 98765), ("trend", trend)):
            with self.subTest(key=key):
                tree = self._tree(lambda v, k=key, x=value: v["metrics"][4].update({k: x}))
                code, err = tree.build()
                self.assertNotEqual(code, 0, err)
                self.assertFalse((tree.root / "dist").exists())
                self.assertIn(f"metrics.json: $.metrics[4].{key}: C7", err)
                self.assertNotIn("98765", err)

    def test_tc027_generator_refuses_no_value_metric_with_value(self):
        for index, key, value in (
            (3, "value", 98765),
            (4, "value", 98765),
            (4, "trend", [{"label": "fake-a", "value": 1}, {"label": "fake-b", "value": 2}]),
        ):
            with self.subTest(index=index, key=key):
                d, cleanup = temp_content()
                self.addCleanup(cleanup)
                v = load(d / "metrics.json")
                v["metrics"][index][key] = value
                dump(d / "metrics.json", v)
                tmp = Path(tempfile.mkdtemp(prefix="ps075-"))
                self.addCleanup(lambda t=tmp: shutil.rmtree(t, ignore_errors=True))
                code, err = run_build(d, tmp / "dist")
                self.assertEqual(code, 1)
                self.assertEqual(err.splitlines(), [f"{d / 'metrics.json'}: $.metrics[{index}].{key}: 生成"])
                self.assertNotIn("98765", err)
                self.assertFalse((tmp / "dist" / "metrics.html").exists())

    def test_tc027_generator_refuses_non_finite_trend_with_one_line(self):
        for name, bad in (("inf", float("inf")), ("nan", float("nan")), ("neg-inf", float("-inf"))):
            with self.subTest(case=name):
                d, cleanup = temp_content()
                self.addCleanup(cleanup)
                v = load(d / "metrics.json")
                idx = next(i for i, m in enumerate(v["metrics"]) if "trend" in m)
                v["metrics"][idx]["trend"][-1]["value"] = bad
                dump(d / "metrics.json", v)
                tmp = Path(tempfile.mkdtemp(prefix="ps075-"))
                self.addCleanup(lambda t=tmp: shutil.rmtree(t, ignore_errors=True))
                code, err = run_build(d, tmp / "dist")
                self.assertEqual(code, 1)
                last = len(v["metrics"][idx]["trend"]) - 1
                self.assertEqual(err.splitlines(), [f"{d / 'metrics.json'}: $.metrics[{idx}].trend[{last}].value: 生成"])
                self.assertNotIn("Traceback", err)
                self.assertFalse((tmp / "dist" / "metrics.html").exists())


if __name__ == "__main__":
    unittest.main()
