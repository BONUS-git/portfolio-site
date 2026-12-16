import unittest

from tests.support import CONTENT, dump, load, run_verify, temp_content


class Tc017MetricIdRefs(unittest.TestCase):
    def setUp(self):
        self.dir, cleanup = temp_content()
        self.addCleanup(cleanup)

    def _edit(self, name, fn):
        p = self.dir / name
        v = load(p)
        fn(v)
        dump(p, v)

    def test_tc017_unique_existing_ids_pass(self):
        code, err = run_verify(CONTENT)
        self.assertEqual(code, 0, err)

    def test_tc017_duplicate_metric_id_fails(self):
        def dup(v):
            v["metrics"][1]["id"] = v["metrics"][0]["id"]
        self._edit("metrics.json", dup)
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertIn("metrics.json: $.metrics[1].id: スキーマ", err)
        self.assertNotIn(load(self.dir / "metrics.json")["metrics"][0]["id"], err)

    def test_tc017_duplicate_highlight_fails(self):
        def dup(v):
            v["metric_highlights"] = [v["metric_highlights"][0]] * 2
        self._edit("overview.json", dup)
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertIn("overview.json: $.metric_highlights[1]: スキーマ", err)

    def test_tc017_unknown_highlight_id_fails(self):
        self._edit("overview.json", lambda v: v.update(metric_highlights=["fake-unknown-metric"]))
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertIn("overview.json: $.metric_highlights[0]: スキーマ", err)
        self.assertNotIn("fake-unknown-metric", err)


if __name__ == "__main__":
    unittest.main()
