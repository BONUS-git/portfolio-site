import re
import unittest

from tests.support import CONTENT, SAMPLE, build_pages, dump, load, run_dist, run_verify, temp_content

CARD = re.compile(r'<li class="mcard" data-metric="([^"]+)">(.*?)</li>', re.DOTALL)
IDS = ("test-pass-rate", "development-time", "ai-execution-time")
FIELDS = ("label", "definition", "method", "period", "source", "measurement")
SECRET_VALUE = 98765


def _by_id(data):
    return {m["id"]: m for m in data["metrics"]}


def _index(data, mid):
    return [m["id"] for m in data["metrics"]].index(mid)


class Tc079TestAndTimeMetrics(unittest.TestCase):
    def _content(self, edit):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        v = load(d / "metrics.json")
        edit(v)
        dump(d / "metrics.json", v)
        return d, v

    def test_tc079_sample_has_six_fields_and_passes_checks(self):
        by_id = _by_id(load(SAMPLE / "metrics.json"))
        for mid in IDS:
            for f in FIELDS:
                self.assertTrue(by_id[mid].get(f), (mid, f))
        self.assertEqual(by_id["test-pass-rate"]["measurement"], "measured")
        self.assertNotEqual(by_id["development-time"]["measurement"], by_id["ai-execution-time"]["measurement"])
        self.assertNotEqual(by_id["development-time"]["source"], by_id["ai-execution-time"]["source"])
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

    def test_tc079_real_content_passes_verify_build_and_dist_check(self):
        self.assertEqual(run_verify(CONTENT), (0, ""))
        out, cleanup = build_pages(CONTENT)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))

    def test_tc079_no_record_shape_shows_note_instead_of_value(self):
        def edit(v):
            by_id = _by_id(v)
            t = by_id["test-pass-rate"]
            t["measurement"] = "in-progress"
            t.pop("value")
            t.pop("unit", None)
            d = by_id["development-time"]
            d["measurement"] = "not-measured"
            d.pop("value")
            d.pop("unit", None)

        d, v = self._content(edit)
        code, err = run_verify(d)
        self.assertEqual(code, 0, err)
        out, cleanup = build_pages(d)
        self.addCleanup(cleanup)
        page = (out / "metrics.html").read_text(encoding="utf-8")
        cards = {m.group(1): m.group(2) for m in CARD.finditer(page)}
        by_id = _by_id(v)
        for mid, label in (("test-pass-rate", "計測中"), ("development-time", "未計測")):
            with self.subTest(metric=mid):
                self.assertIn(f'<p class="mval mval-none">{label}</p>', cards[mid])
                self.assertIn(f'<p class="mfrac">{by_id[mid]["note"]}</p>', cards[mid])

    def test_tc079_failing_shapes_report_path_without_value(self):
        data = load(SAMPLE / "metrics.json")
        i_test = _index(data, "test-pass-rate")
        i_dev = _index(data, "development-time")
        i_ai = _index(data, "ai-execution-time")

        def in_progress_with_value(v):
            v["metrics"][i_test].update(measurement="in-progress", value=SECRET_VALUE)

        def dev_measured(v):
            v["metrics"][i_dev]["measurement"] = "measured"

        def dev_estimated(v):
            v["metrics"][i_dev]["measurement"] = "estimated"

        def ai_manual(v):
            v["metrics"][i_ai]["measurement"] = "manual"

        def no_source(v):
            v["metrics"][i_ai].pop("source")

        cases = (
            ("in-progress-with-value", in_progress_with_value, f"$.metrics[{i_test}].value: C7"),
            ("dev-measured", dev_measured, f"$.metrics[{i_dev}].measurement: C7"),
            ("dev-estimated", dev_estimated, f"$.metrics[{i_dev}].measurement: C7"),
            ("ai-manual", ai_manual, f"$.metrics[{i_ai}].measurement: C7"),
            ("no-source", no_source, f"$.metrics[{i_ai}].source: C7"),
        )
        for name, edit, line in cases:
            with self.subTest(case=name):
                d, _ = self._content(edit)
                code, err = run_verify(d)
                self.assertNotEqual(code, 0, err)
                self.assertIn(f"metrics.json: {line}", err)
                self.assertNotIn(str(SECRET_VALUE), err)


if __name__ == "__main__":
    unittest.main()
