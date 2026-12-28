import re
import unittest

from tests.support import CONTENT, SAMPLE, build_pages, dump, load, run_dist, run_verify, temp_content

CARD = re.compile(r'<li class="mcard" data-metric="([^"]+)">(.*?)</li>', re.DOTALL)
IDS = ("defects-found", "defects-fixed", "defects-open")
FIELDS = ("label", "definition", "method", "period", "source", "measurement")
# `FAKE-` で始まらない（C5 の除外に当たらない）チケットの ID の形。文字列をつないで組み立てる
TICKET_LIKE = "メモ BUGFAKE" + "-123"


def _index(data, mid):
    return [m["id"] for m in data["metrics"]].index(mid)


class Tc080DefectMetrics(unittest.TestCase):
    def _content(self, edit):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        v = load(d / "metrics.json")
        edit(v)
        dump(d / "metrics.json", v)
        return d

    def test_tc080_sample_has_three_counts_and_passes_checks(self):
        data = load(SAMPLE / "metrics.json")
        by_id = {m["id"]: m for m in data["metrics"]}
        for mid in IDS:
            for f in FIELDS:
                self.assertTrue(by_id[mid].get(f), (mid, f))
        self.assertEqual(len({by_id[m]["period"] for m in IDS}), 1)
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

    def test_tc080_real_content_passes_verify_build_and_dist_check(self):
        self.assertEqual(run_verify(CONTENT), (0, ""))
        out, cleanup = build_pages(CONTENT)
        self.addCleanup(cleanup)
        self.assertEqual(run_dist(out), (0, ""))

    def test_tc080_ticket_id_shape_fails_c5(self):
        data = load(SAMPLE / "metrics.json")
        i = _index(data, "defects-found")
        for key in ("label", "definition", "source"):
            with self.subTest(key=key):
                d = self._content(lambda v, k=key: v["metrics"][i].update({k: v["metrics"][i][k] + TICKET_LIKE}))
                code, err = run_verify(d)
                self.assertNotEqual(code, 0, err)
                self.assertIn(f"metrics.json: $.metrics[{i}].{key}: C5", err)
                self.assertNotIn(TICKET_LIKE.split()[-1], err)

    def test_tc080_period_mismatch_and_missing_count_fail_without_value(self):
        data = load(SAMPLE / "metrics.json")
        i_found = _index(data, "defects-found")
        i_fixed = _index(data, "defects-fixed")
        i_open = _index(data, "defects-open")

        d = self._content(lambda v: v["metrics"][i_fixed].update(period="架空の期間: 1999-01 から 1999-03"))
        code, err = run_verify(d)
        self.assertNotEqual(code, 0, err)
        for i in (i_found, i_fixed, i_open):
            self.assertIn(f"metrics.json: $.metrics[{i}].period: C7", err)

        d = self._content(lambda v: v["metrics"].pop(i_open))
        code, err = run_verify(d)
        self.assertNotEqual(code, 0, err)
        self.assertIn(f"metrics.json: $.metrics[{i_found}].id: C7", err)
        self.assertIn(f"metrics.json: $.metrics[{i_fixed}].id: C7", err)
        self.assertNotIn("件", err)

    def test_tc080_non_string_id_and_period_do_not_crash_c7(self):
        data = load(SAMPLE / "metrics.json")
        i_found = _index(data, "defects-found")
        i_fixed = _index(data, "defects-fixed")

        d = self._content(lambda v: v["metrics"][i_fixed].update(period=["架空の期間"]))
        code, err = run_verify(d)
        self.assertNotEqual(code, 0, err)
        self.assertNotIn("Traceback", err)
        self.assertNotIn("TypeError", err)
        self.assertIn(f"metrics.json: $.metrics[{i_fixed}].period", err)

        d = self._content(lambda v: v["metrics"][i_found].update(id=["defects-found"]))
        code, err = run_verify(d)
        self.assertNotEqual(code, 0, err)
        self.assertNotIn("Traceback", err)
        self.assertNotIn("TypeError", err)
        self.assertIn(f"metrics.json: $.metrics[{i_found}].id", err)


if __name__ == "__main__":
    unittest.main()
