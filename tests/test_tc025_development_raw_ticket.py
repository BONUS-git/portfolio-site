import unittest

from tests.support import TempBuildTree, build_pages, dump, load, run_verify, temp_content, CONTENT

# 偽の値は文字列をつないで組み立てる
FAKE_ID = "AB" + "C-123"
FAKE_BODY = "- [" + " ] 受け入れの項目"
FAKE_COPIES = {
    "checkbox": FAKE_BODY,
    "status-ja": "状" + "態: open",
    "heading": "## 受け入れ" + "確認",
}
RAW_FIELDS = ("ticket", "ticket_id", "id", "body", "description", "assignee")


def _first_of(data, section):
    return data[section][0]


class Tc025DevelopmentRawTicket(unittest.TestCase):
    def setUp(self):
        self.dir, cleanup = temp_content()
        self.addCleanup(cleanup)
        self.path = self.dir / "development.json"
        self.original = load(CONTENT / "development.json")

    def _verify(self, data):
        dump(self.path, data)
        return run_verify(self.dir)

    def test_tc025_sample_has_no_raw_ticket_fields(self):
        for section in ("projects", "history", "next"):
            for item in self.original[section]:
                self.assertFalse(set(item) & set(RAW_FIELDS), section)

    def test_tc025_raw_ticket_fields_fail_schema_in_every_level(self):
        for field in RAW_FIELDS:
            for section in ("projects", "history", "next", None):
                with self.subTest(field=field, section=section):
                    data = load(CONTENT / "development.json")
                    if section is None:
                        data[field] = "内容"
                        path = "$"
                    else:
                        _first_of(data, section)[field] = "内容"
                        path = f"$.{section}[0]"
                    code, err = self._verify(data)
                    self.assertEqual(code, 1)
                    self.assertIn(f"development.json: {path}: スキーマ", err)

    def test_tc025_ticket_id_in_a_field_fails_with_c5_and_value_is_not_printed(self):
        fields = (("projects", "name"), ("projects", "summary"), ("history", "title"), ("history", "resolution"),
                  ("next", "text"))
        for section, field in fields:
            with self.subTest(section=section, field=field):
                data = load(CONTENT / "development.json")
                item = next(h for h in data[section] if field in h)
                item[field] = "前置き " + FAKE_ID + " 後ろ"
                idx = data[section].index(item)
                code, err = self._verify(data)
                self.assertEqual(code, 1)
                self.assertTrue(
                    any(l.endswith(f"development.json: $.{section}[{idx}].{field}: C5") for l in err.splitlines()), err)
                self.assertNotIn(FAKE_ID, err)

    def test_tc025_ticket_body_copy_fails_with_c5_and_value_is_not_printed(self):
        for name, fake in FAKE_COPIES.items():
            with self.subTest(name=name):
                data = load(CONTENT / "development.json")
                data["history"][0]["title"] = "前置き。\n" + fake + "\n続き。"
                code, err = self._verify(data)
                self.assertEqual(code, 1)
                self.assertIn("development.json: $.history[0].title: C5", err)
                self.assertNotIn(fake, err)

    def test_tc025_extra_field_value_is_never_written_to_the_page(self):
        data = load(CONTENT / "development.json")
        data["history"][0]["ticket"] = FAKE_ID
        data["history"][0]["body"] = "内部の本文の写し"
        dump(self.path, data)
        out, cleanup = build_pages(self.dir)  # 検証を通さずに生成しても、決まった欄しか読まない
        self.addCleanup(cleanup)
        page = (out / "development.html").read_text(encoding="utf-8")
        self.assertNotIn(FAKE_ID, page)
        self.assertNotIn("内部の本文の写し", page)

    def test_tc025_build_script_stops_and_leaves_no_dist(self):
        cases = {
            "extra-field": (lambda d: d["history"][0].update(ticket=FAKE_ID), "development.json: $.history[0]: スキーマ"),
            "id-in-title": (lambda d: d["history"][0].update(title="前置き " + FAKE_ID), "development.json: $.history[0].title: C5"),
        }
        for name, (edit, expected) in cases.items():
            with self.subTest(name=name):
                tree = TempBuildTree()
                self.addCleanup(tree.cleanup)
                p = tree.root / "content" / "development.json"
                data = load(p)
                edit(data)
                dump(p, data)
                code, err = tree.build()
                self.assertNotEqual(code, 0, err)
                self.assertIn(expected, err)
                self.assertNotIn(FAKE_ID, err)
                self.assertNotIn("build: ok", err)
                self.assertFalse((tree.root / "dist").exists(), "dist/ が残った")
                self.assertFalse((tree.root / "dist" / "development.html").exists())


if __name__ == "__main__":
    unittest.main()
