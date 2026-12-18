import contextlib
import io
import unittest

from tests.support import dump, load, run_verify, temp_content


class Tc005SchemaFailures(unittest.TestCase):
    def setUp(self):
        self.dir, self.cleanup = temp_content()
        self.addCleanup(self.cleanup)

    def _edit(self, name, fn):
        p = self.dir / name
        v = load(p)
        fn(v)
        dump(p, v)

    def test_tc005_valid_data_passes(self):
        code, err = run_verify(self.dir)
        self.assertEqual(code, 0, err)

    def test_tc005_missing_required_field_fails(self):
        self._edit("overview.json", lambda v: v.pop("tagline"))
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertIn("overview.json: $: スキーマ", err)

    def test_tc005_wrong_type_fails(self):
        self._edit("developer.json", lambda v: v.update(years="1234"))
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertIn("developer.json: $.years: スキーマ", err)
        self.assertNotIn("1234", err)  # 値は出さない

    def test_tc005_unknown_field_fails(self):
        self._edit("metrics.json", lambda v: v["metrics"][0].update(extra="x"))
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertIn("metrics.json: $.metrics[0]: スキーマ", err)

    def test_tc005_bad_metric_id_and_empty_highlights_fail(self):
        self._edit("metrics.json", lambda v: v["metrics"][0].update(id="Bad_ID"))
        self.assertEqual(run_verify(self.dir)[0], 1)
        self.dir2, c2 = temp_content()
        self.addCleanup(c2)
        p = self.dir2 / "overview.json"
        v = load(p)
        v["metric_highlights"] = []
        dump(p, v)
        self.assertEqual(run_verify(self.dir2)[0], 1)

    def test_tc005_missing_file_fails(self):
        (self.dir / "updates.json").unlink()
        self.assertEqual(run_verify(self.dir)[0], 1)

    def test_tc005_bad_usage_exits_2(self):
        from tools.verify import __main__ as entry
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            self.assertEqual(entry.main([]), 2)
        self.assertEqual(err.getvalue(), entry.USAGE + "\n")

    def test_tc005_unknown_schema_keyword_fails(self):
        from tools.verify.schema import validate
        self.assertNotEqual(validate("a", {"type": "string", "format": "email"}), [])


if __name__ == "__main__":
    unittest.main()
