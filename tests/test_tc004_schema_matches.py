import unittest

from tests.support import CONTENT, ROOT, SCHEMA, SECTIONS, load, run_verify


class Tc004SchemaMatches(unittest.TestCase):
    def test_tc004_six_schemas_exist(self):
        for name in SECTIONS:
            self.assertTrue((SCHEMA / f"{name}.schema.json").is_file(), name)

    def test_tc004_content_matches_schemas(self):
        code, err = run_verify(CONTENT)
        self.assertEqual(code, 0, err)

    def test_tc004_metric_id_pattern_and_highlights_min_items(self):
        mid = load(SCHEMA / "metrics.schema.json")["properties"]["metrics"]["items"]["properties"]["id"]
        self.assertEqual(mid["pattern"], "^[a-z][a-z0-9-]*$")
        hl = load(SCHEMA / "overview.schema.json")["properties"]["metric_highlights"]
        self.assertGreaterEqual(hl["minItems"], 1)

    def test_tc004_highlights_refer_to_existing_unique_metric_ids(self):
        ids = [m["id"] for m in load(CONTENT / "metrics.json")["metrics"]]
        self.assertEqual(len(ids), len(set(ids)))
        hl = load(CONTENT / "overview.json")["metric_highlights"]
        self.assertEqual(len(hl), len(set(hl)))
        for i in hl:
            self.assertIn(i, ids)

    def test_tc004_check_sh_runs_schema_check(self):
        text = (ROOT / "scripts" / "check.sh").read_text(encoding="utf-8")
        self.assertIn("python3 -m tools.verify content", text)
        self.assertNotIn("tools.verify.schema", text)


if __name__ == "__main__":
    unittest.main()
