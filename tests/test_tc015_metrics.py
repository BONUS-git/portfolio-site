import unittest

from tests.support import CONTENT, dump, load, run_verify, temp_content
from tools.verify import check_c7


def _has(err, suffix):
    return any(line.endswith(suffix) for line in err.splitlines())


class Tc015Metrics(unittest.TestCase):
    def setUp(self):
        self.dir, cleanup = temp_content()
        self.addCleanup(cleanup)
        self.path = self.dir / "metrics.json"

    def _reset(self):
        dump(self.path, load(CONTENT / "metrics.json"))

    def _edit(self, fn):
        v = load(self.path)
        fn(v)
        dump(self.path, v)

    def test_tc015_sample_passes(self):
        code, err = run_verify(CONTENT)
        self.assertEqual((code, err), (0, ""))

    def test_tc015_missing_definition_period_measurement_fail_with_c7(self):
        for key in ("definition", "period", "measurement"):
            with self.subTest(key=key):
                self._edit(lambda v, k=key: v["metrics"][0].pop(k))
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertTrue(_has(err, f"metrics.json: $.metrics[0].{key}: C7"), err)
                self._reset()

    def test_tc015_blank_definition_or_period_fails_with_c7(self):
        for key in ("definition", "period"):
            for blank in ("   ", "　　", " \t"):
                with self.subTest(key=key, blank=repr(blank)):
                    self._edit(lambda v, k=key, b=blank: v["metrics"][1].update({k: b}))
                    code, err = run_verify(self.dir)
                    self.assertEqual(code, 1)
                    self.assertTrue(_has(err, f"metrics.json: $.metrics[1].{key}: C7"), err)
                    self.assertNotIn("スキーマ", err)
                    self._reset()

    def test_tc015_unknown_measurement_fails_with_c7(self):
        self._edit(lambda v: v["metrics"][2].update(measurement="fake-kind"))
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertTrue(_has(err, "metrics.json: $.metrics[2].measurement: C7"), err)
        self.assertNotIn("fake-kind", err)

    def test_tc015_schema_line_comes_after_c7_on_same_field(self):
        self._edit(lambda v: v["metrics"][2].update(measurement="fake-kind"))
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        suffixes = [l.split(": ", 1)[1] for l in err.splitlines() if "$.metrics[2].measurement" in l]
        self.assertEqual(suffixes, ["$.metrics[2].measurement: C7", "$.metrics[2].measurement: スキーマ"], err)

    def test_tc015_not_measured_with_value_fails_with_c7(self):
        self._edit(lambda v: v["metrics"][3].update(value=98765))
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertTrue(_has(err, "metrics.json: $.metrics[3].value: C7"), err)
        self.assertNotIn("98765", err)

    def test_tc015_not_measured_without_value_passes(self):
        self.assertNotIn("value", load(self.path)["metrics"][3])
        self._edit(lambda v: v["metrics"][3].update(unit="回"))
        code, err = run_verify(self.dir)
        self.assertEqual((code, err), (0, ""))

    def test_tc015_in_progress_with_value_fails_with_c7(self):
        self.assertEqual(load(self.path)["metrics"][4]["measurement"], "in-progress")
        self._edit(lambda v: v["metrics"][4].update(value=98765))
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertTrue(_has(err, "metrics.json: $.metrics[4].value: C7"), err)
        self.assertNotIn("98765", err)

    def test_tc015_no_value_measurement_with_trend_fails_with_c7(self):
        trend = [{"label": "fake-a", "value": 1}, {"label": "fake-b", "value": 2}]
        for index in (3, 4):  # 未計測・計測中
            with self.subTest(index=index):
                self._edit(lambda v, i=index: v["metrics"][i].update(trend=trend))
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertTrue(_has(err, f"metrics.json: $.metrics[{index}].trend: C7"), err)
                self._reset()

    def test_tc015_in_progress_without_value_passes(self):
        item = load(self.path)["metrics"][4]
        self.assertEqual((item["measurement"], "value" in item, "trend" in item), ("in-progress", False, False))
        code, err = run_verify(self.dir)
        self.assertEqual((code, err), (0, ""))

    def test_tc015_non_finite_value_or_trend_fails_with_c7(self):
        cases = (
            ("value", lambda m: m.update(value=float("inf")), "$.metrics[0].value"),
            ("trend-nan", lambda m: m.update(trend=[{"label": "fake-a", "value": 1}, {"label": "fake-b", "value": float("nan")}]),
             "$.metrics[0].trend[1].value"),
            ("trend-inf", lambda m: m.update(trend=[{"label": "fake-a", "value": float("-inf")}, {"label": "fake-b", "value": 2}]),
             "$.metrics[0].trend[0].value"),
        )
        for name, change, path in cases:
            with self.subTest(case=name):
                self._edit(lambda v, c=change: c(v["metrics"][0]))
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertTrue(_has(err, f"metrics.json: {path}: C7"), err)
                self._reset()

    def test_tc015_find_c7_ignores_wrong_types(self):
        for bad in (None, [], "x", 3, {"metrics": "x"}, {"metrics": None}, {"metrics": [1, "a", None, []]}):
            with self.subTest(bad=repr(bad)):
                self.assertEqual(check_c7.find_c7(bad), [])


if __name__ == "__main__":
    unittest.main()
