import os
import unittest

from tests.support import CONTENT, dump, load, run_verify, temp_content

# 偽の値は文字列をつないで組み立てる（S-16 の点検がこのファイル自身に当たらないように）
FAKE_C1 = "AKIA" + "FAKE" * 4
C_LINE_ITEMS = ("C1", "C2", "C3", "C4", "C5", "C6")


def c_lines(err):
    return [l for l in err.splitlines() if l.rsplit(": ", 1)[-1] in C_LINE_ITEMS]


class Tc066SchemaFailedTexts(unittest.TestCase):
    def setUp(self):
        self.dir, cleanup = temp_content()
        self.addCleanup(cleanup)

    def _break_name_and_set(self, text):
        p = self.dir / "developer.json"
        v = load(p)
        v["name"] = "あ" * 201
        v["strengths"][0] = text
        dump(p, v)

    def test_tc066_sample_passes(self):
        code, err = run_verify(CONTENT)
        self.assertEqual((code, err), (0, ""))

    def test_tc066_schema_failure_and_c1_both_reported(self):
        self._break_name_and_set("前置き " + FAKE_C1 + " 後ろ")
        code, err = run_verify(self.dir)
        lines = err.splitlines()
        self.assertEqual(code, 1)
        self.assertTrue(any(l.endswith("developer.json: $.name: スキーマ") for l in lines), err)
        self.assertTrue(any(l.endswith("developer.json: $.strengths[0]: C1") for l in lines), err)
        self.assertNotIn(FAKE_C1, err)

    def test_tc066_schema_failure_and_c4_reported(self):
        self._break_name_and_set("connect to db.internal now")
        code, err = run_verify(self.dir)
        lines = err.splitlines()
        self.assertEqual(code, 1)
        self.assertTrue(any(l.endswith("developer.json: $.name: スキーマ") for l in lines), err)
        self.assertTrue(any(l.endswith("developer.json: $.strengths[0]: C4") for l in lines), err)

    def test_tc066_unreadable_json_has_no_c_lines(self):
        (self.dir / "developer.json").write_text('{"strengths": ["' + FAKE_C1 + '"', encoding="utf-8")
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertTrue(any(l.endswith("developer.json: $: スキーマ") for l in err.splitlines()), err)
        self.assertEqual(c_lines(err), [], err)
        self.assertNotIn(FAKE_C1, err)
        self.assertNotIn("Traceback", err)

    def test_tc066_deeply_nested_json_has_no_traceback(self):
        (self.dir / "developer.json").write_text("[" * 1500 + "]" * 1500, encoding="utf-8")
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertTrue(any(l.endswith("developer.json: $: スキーマ") for l in err.splitlines()), err)
        self.assertNotIn("Traceback", err)
        self.assertNotIn("RecursionError", err)

    def test_tc066_extremely_deep_json_has_no_traceback(self):
        (self.dir / "developer.json").write_text("[" * 200000 + "]" * 200000, encoding="utf-8")
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertTrue(any(l.endswith("developer.json: $: スキーマ") for l in err.splitlines()), err)
        self.assertNotIn("Traceback", err)
        self.assertNotIn("RecursionError", err)
        self.assertNotIn(os.sep + "tools" + os.sep, err)

    def test_tc066_unknown_keys_are_not_echoed(self):
        p = self.dir / "developer.json"
        v = load(p)
        forged = FAKE_C1 + "\nforged.json: $: C9"
        v[forged] = "x"
        v["extra_ok"] = FAKE_C1
        v["name"] = "あ" * 201
        v[FAKE_C1] = {"inner": FAKE_C1}
        dump(p, v)
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertNotIn(FAKE_C1, err)
        self.assertNotIn("forged.json", err)
        for l in err.splitlines():
            self.assertTrue(l.startswith(str(self.dir)) or l.endswith(("スキーマ", *C_LINE_ITEMS)), l)
        self.assertTrue(any(l.endswith("developer.json: $: C1") for l in err.splitlines()), err)

    def test_tc066_c1_shaped_key_with_c4_value_is_not_echoed(self):
        p = self.dir / "developer.json"
        v = load(p)
        v["name"] = "あ" * 201
        v[FAKE_C1] = "http://" + "local" + "host/"
        dump(p, v)
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertNotIn(FAKE_C1, err)
        self.assertTrue(any(l.endswith("developer.json: $: C4") for l in err.splitlines()), err)

    def test_tc066_c4_shaped_key_with_c1_value_is_not_echoed(self):
        p = self.dir / "developer.json"
        v = load(p)
        key = "local" + "host"
        v["name"] = "あ" * 201
        v[key] = FAKE_C1
        dump(p, v)
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertNotIn(key, err)
        self.assertNotIn(FAKE_C1, err)
        self.assertTrue(any(l.endswith("developer.json: $: C1") for l in err.splitlines()), err)

    def test_tc066_c4_shaped_joined_key_path_is_not_echoed(self):
        c4_value = "http://" + "local" + "host/"
        joined = "db" + "." + "internal"
        cases = (
            ({"internal": c4_value}, "developer.json: $.db: C4"),
            ({"internal": {"port": c4_value}}, "developer.json: $.db.port: C4"),
        )
        for db, expected in cases:
            with self.subTest(expected=expected):
                p = self.dir / "developer.json"
                v = load(p)
                v["name"] = "あ" * 201
                v["db"] = db
                dump(p, v)
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertNotIn(joined, err)
                self.assertTrue(any(l.endswith(expected) for l in err.splitlines()), err)
                for l in err.splitlines():
                    self.assertTrue(l.startswith(str(self.dir)) and l.endswith(("スキーマ", *C_LINE_ITEMS)), l)

    def test_tc066_symlinked_json_has_no_c_lines(self):
        outside = self.dir.parent / "outside.json"
        v = load(self.dir / "developer.json")
        v["strengths"][0] = FAKE_C1
        dump(outside, v)
        target = self.dir / "developer.json"
        target.unlink()
        os.symlink(outside, target)
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertEqual(c_lines(err), [], err)
        self.assertNotIn(FAKE_C1, err)

    def test_tc066_layout_refused_json_has_no_c_lines(self):
        dump(self.dir / "extra.json", {"note": FAKE_C1})
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertTrue(any(l.endswith("extra.json: $: スキーマ") for l in err.splitlines()), err)
        self.assertEqual(c_lines(err), [], err)
        self.assertNotIn(FAKE_C1, err)


if __name__ == "__main__":
    unittest.main()
