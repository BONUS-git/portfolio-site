"""TC-093: 内部の設定の欄とチケットの ID を混ぜたコンテンツは、公開前検証で失敗する。
失敗の出力は行だけで、値・ID を出さない。"""
import re
import unittest

from tests.support import CONTENT, dump, load, run_verify, temp_content

# 偽の値は文字列をつないで組み立てる
INTERNAL_KEY = "internal_" + "settings"
INTERNAL_VALUE = {"queue": "架空の内部の設定 " + "FAKE-" + "INTERNAL-VALUE"}
FAKE_ID = "架空の更新 FAKE-0 と " + "TKT" + "-" + "42"
MARKER = "TKT" + "-" + "42"
LINE = re.compile(r"^.+: \$[^:]*: (スキーマ|C[1-7])$")


class Tc093NoInternalFields(unittest.TestCase):
    def setUp(self):
        self.dir, cleanup = temp_content()
        self.addCleanup(cleanup)

    def _lines(self, err):
        lines = err.strip().splitlines()
        self.assertTrue(lines)
        for line in lines:
            self.assertRegex(line, LINE)
        for secret in (MARKER, "INTERNAL-VALUE", INTERNAL_KEY, "FAKE-0"):
            self.assertNotIn(secret, err)
        return lines

    def _has(self, lines, name, where, kind):
        self.assertIn(f"{self.dir / name}: {where}: {kind}", lines)

    def _edit(self, name, fn):
        p = self.dir / name
        v = load(p)
        fn(v)
        dump(p, v)

    def _internal(self):
        def dev(v):
            v[INTERNAL_KEY] = INTERNAL_VALUE
            v["projects"][0][INTERNAL_KEY] = INTERNAL_VALUE
        self._edit("development.json", dev)
        self._edit("metrics.json", lambda v: v["metrics"][0].__setitem__(INTERNAL_KEY, INTERNAL_VALUE))
        self._edit("updates.json", lambda v: v[0].__setitem__(INTERNAL_KEY, INTERNAL_VALUE))

    def _ids(self):
        self._edit("development.json", lambda v: v["history"][0].__setitem__("title", FAKE_ID))
        self._edit("metrics.json", lambda v: v["metrics"][0].__setitem__("note", FAKE_ID))
        self._edit("updates.json", lambda v: v[0].__setitem__("summary", FAKE_ID))

    def test_tc093_sample_passes(self):
        self.assertEqual(run_verify(CONTENT), (0, ""))

    def test_tc093_internal_fields_fail_with_schema(self):
        self._internal()
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        lines = self._lines(err)
        self._has(lines, "development.json", "$", "スキーマ")
        self._has(lines, "development.json", "$.projects[0]", "スキーマ")
        self._has(lines, "metrics.json", "$.metrics[0]", "スキーマ")
        self._has(lines, "updates.json", "$[0]", "スキーマ")

    def test_tc093_ticket_ids_fail_with_c5(self):
        self._ids()
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        lines = self._lines(err)
        self._has(lines, "development.json", "$.history[0].title", "C5")
        self._has(lines, "metrics.json", "$.metrics[0].note", "C5")
        self._has(lines, "updates.json", "$[0].summary", "C5")

    def test_tc093_both_in_same_files_report_both(self):
        self._internal()
        self._ids()
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        lines = self._lines(err)
        self._has(lines, "development.json", "$.history[0].title", "C5")
        self._has(lines, "development.json", "$.projects[0]", "スキーマ")
        self._has(lines, "metrics.json", "$.metrics[0].note", "C5")
        self._has(lines, "metrics.json", "$.metrics[0]", "スキーマ")
        self._has(lines, "updates.json", "$[0].summary", "C5")
        self._has(lines, "updates.json", "$[0]", "スキーマ")


if __name__ == "__main__":
    unittest.main()
