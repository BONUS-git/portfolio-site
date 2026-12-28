import html
import re
import unittest

from tests.support import CONTENT, SAMPLE, TempBuildTree, build_pages, dump, load, run_dist, run_verify, temp_content

CARD = re.compile(r'<li class="mcard" data-metric="([^"]+)">(.*?)</li>', re.DOTALL)
IDS = (
    "autonomous-execution-rate",
    "autonomous-completion-rate",
    "intervention-count",
    "intervention-density",
    "approval-count",
)
SECRET_VALUE = 98765


def _by_id(data):
    return {m["id"]: m for m in data["metrics"]}


def _index(data, mid):
    return [m["id"] for m in data["metrics"]].index(mid)


class Tc078AutonomyMetrics(unittest.TestCase):
    def _content(self, edit=None):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        v = load(d / "metrics.json")
        if edit:
            edit(v)
            dump(d / "metrics.json", v)
        return d, v

    def test_tc078_sample_passes_verify_build_and_dist_check(self):
        code, err = run_verify(SAMPLE)
        self.assertEqual(code, 0, err)
        out, cleanup = build_pages(SAMPLE)
        self.addCleanup(cleanup)
        code, err = run_dist(out)
        self.assertEqual(code, 0, err)
        page = (out / "metrics.html").read_text(encoding="utf-8")
        cards = {m.group(1) for m in CARD.finditer(page)}
        for mid in IDS:
            self.assertIn(mid, cards)

    def test_tc078_real_content_passes_verify_build_and_dist_check(self):
        self.assertEqual(run_verify(CONTENT), (0, ""))
        out, cleanup = build_pages(CONTENT)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))

    def test_tc078_definitions_and_method_wording(self):
        by_id = _by_id(load(SAMPLE / "metrics.json"))
        self.assertNotEqual(by_id["autonomous-execution-rate"]["definition"],
                            by_id["autonomous-completion-rate"]["definition"])
        method = by_id["autonomous-completion-rate"]["method"]
        for word in ("分母", "分子", "公開の前の承認は除く"):
            self.assertIn(word, method)
        self.assertEqual(by_id["intervention-count"]["period"], by_id["intervention-density"]["period"])
        self.assertIn("公開の前の承認は数えない", by_id["intervention-density"]["definition"])

    def test_tc078_execution_rate_label(self):
        by_id = _by_id(load(SAMPLE / "metrics.json"))
        label = by_id["autonomous-execution-rate"]["label"]
        old = "自動で完了した変更の割合"
        self.assertIn("実行率", label)
        self.assertNotIn("完了", label)
        self.assertNotIn(old, label)
        self.assertNotEqual(label, by_id["autonomous-completion-rate"]["label"])
        out, cleanup = build_pages(SAMPLE)
        self.addCleanup(cleanup)
        metrics_page = (out / "metrics.html").read_text(encoding="utf-8")
        index_page = (out / "index.html").read_text(encoding="utf-8")
        cards = {m.group(1): m.group(2) for m in CARD.finditer(metrics_page)}
        self.assertIn(f"<h3>{html.escape(label)}</h3>", cards["autonomous-execution-rate"])
        self.assertIn(html.escape(label), index_page)
        self.assertNotIn(old, metrics_page)
        self.assertNotIn(old, index_page)

    def test_tc078_in_progress_shows_note_instead_of_value(self):
        out, cleanup = build_pages(SAMPLE)
        self.addCleanup(cleanup)
        page = (out / "metrics.html").read_text(encoding="utf-8")
        cards = {m.group(1): m.group(2) for m in CARD.finditer(page)}
        by_id = _by_id(load(SAMPLE / "metrics.json"))
        for mid in ("intervention-count", "intervention-density"):
            with self.subTest(metric=mid):
                self.assertIn('<p class="mval mval-none">計測中</p>', cards[mid])
                self.assertIn(f'<p class="mfrac">{by_id[mid]["note"]}</p>', cards[mid])

    def test_tc078_failing_shapes_report_path_without_value(self):
        data = load(SAMPLE / "metrics.json")
        i_exec = _index(data, "autonomous-execution-rate")
        i_comp = _index(data, "autonomous-completion-rate")
        i_cnt = _index(data, "intervention-count")
        i_den = _index(data, "intervention-density")
        i_cost = _index(data, "development-cost")

        def drop_definition(v):
            v["metrics"][i_exec].pop("definition")

        def blank_period(v):
            v["metrics"][i_exec]["period"] = "  "

        def drop_approval(v):
            v["metrics"][i_comp]["method"] = "分母: 着手した数。分子: 完了した数（架空）"

        def change_count_period(v):
            v["metrics"][i_cnt]["period"] = "架空の期間: 1999-01 から"

        def value_on_not_measured(v):
            v["metrics"][i_cost]["value"] = SECRET_VALUE

        def drop_pair(v):
            v["metrics"].pop(i_cnt)

        cases = (
            ("no-definition", drop_definition, [f"$.metrics[{i_exec}].definition: C7"]),
            ("blank-period", blank_period, [f"$.metrics[{i_exec}].period: C7"]),
            ("no-approval", drop_approval, [f"$.metrics[{i_comp}].method: C7"]),
            ("period-differs", change_count_period,
             [f"$.metrics[{i_cnt}].period: C7", f"$.metrics[{i_den}].period: C7"]),
            ("value-on-not-measured", value_on_not_measured, [f"$.metrics[{i_cost}].value: C7"]),
            ("pair-missing", drop_pair, [f"$.metrics[{i_den - (i_cnt < i_den)}].id: C7"]),
        )
        for name, edit, expected in cases:
            with self.subTest(case=name):
                d, _ = self._content(edit)
                code, err = run_verify(d)
                self.assertNotEqual(code, 0, err)
                for line in expected:
                    self.assertIn(f"metrics.json: {line}", err)
                self.assertNotIn(str(SECRET_VALUE), err)

    def test_tc078_period_mismatch_fails_build_script_and_leaves_no_dist(self):
        tree = TempBuildTree()
        self.addCleanup(tree.cleanup)
        p = tree.root / "content" / "metrics.json"
        v = load(p)
        v["metrics"][_index(v, "intervention-count")]["period"] = "架空の期間: 1999-01 から"
        dump(p, v)
        code, err = tree.build()
        self.assertNotEqual(code, 0, err)
        self.assertFalse((tree.root / "dist").exists())
        self.assertIn("C7", err)


if __name__ == "__main__":
    unittest.main()
