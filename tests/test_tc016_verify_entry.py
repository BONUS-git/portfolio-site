import contextlib
import io
import unittest
from pathlib import Path

from tests.support import CONTENT, dump, load, run_verify, temp_content


class Tc016VerifyEntry(unittest.TestCase):
    def setUp(self):
        self.dir, cleanup = temp_content()
        self.addCleanup(cleanup)

    def test_tc016_sample_exits_0(self):
        code, err = run_verify(CONTENT)
        self.assertEqual(code, 0, err)

    def test_tc016_schema_mismatch_exits_1_with_one_line_and_no_value(self):
        p = self.dir / "developer.json"
        v = load(p)
        v["years"] = "FAKE-1234"
        dump(p, v)
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        lines = err.strip().splitlines()
        self.assertEqual(len(lines), 1, err)
        self.assertTrue(lines[0].endswith("developer.json: $.years: スキーマ"), err)
        self.assertNotIn("FAKE-1234", err)

    def test_tc016_broken_json_exits_1(self):
        (self.dir / "metrics.json").write_text("{FAKE-broken", encoding="utf-8")
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertIn("metrics.json: $: スキーマ", err)
        self.assertNotIn("FAKE-broken", err)

    def test_tc016_wrong_top_level_type_exits_1_with_schema_lines_only(self):
        for body in ([], {"metrics": 5}):
            dump(self.dir / "metrics.json", body)
            code, err = run_verify(self.dir)
            self.assertEqual(code, 1, err)
            lines = err.strip().splitlines()
            self.assertTrue(lines, err)
            for line in lines:
                self.assertTrue(line.endswith(": スキーマ"), err)
            self.assertNotIn("Traceback", err)

    def test_tc016_non_utf8_exits_1(self):
        (self.dir / "updates.json").write_bytes(b"\xff\xfe\x00FAKE")
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertIn("updates.json: $: スキーマ", err)

    def test_tc016_missing_file_exits_1(self):
        (self.dir / "updates.json").unlink()
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertIn("スキーマ", err)

    def test_tc016_bad_usage_exits_2(self):
        self.assertEqual(run_verify(None)[0], 2)
        self.assertEqual(run_verify(self.dir, [str(self.dir)])[0], 2)
        self.assertEqual(run_verify(self.dir, ["--fake"])[0], 2)
        self.assertEqual(run_verify("--dist")[0], 2)
        self.assertEqual(run_verify(self.dir / "fake-missing")[0], 2)
        self.assertEqual(run_verify(self.dir / "overview.json")[0], 2)

    def test_tc016_missing_schema_dir_exits_2(self):
        from tools.verify import __main__ as entry
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            self.assertEqual(entry.main([str(CONTENT)], schema_dir=self.dir / "fake-no-schema"), 2)
        self.assertEqual(err.getvalue(), entry.USAGE + "\n")
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            self.assertEqual(entry.main([], schema_dir=self.dir), 2)
        self.assertEqual(err.getvalue(), entry.USAGE + "\n")


if __name__ == "__main__":
    unittest.main()
