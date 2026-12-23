import unittest

from tests.support import CONTENT, dump, load, run_verify, temp_content

SCHEMA = CONTENT.parent / "schema" / "developer.schema.json"
# 型に置かない欄名（FR-028: 会社名・顧客名・個人名・具体的な案件名・連絡先）。`name` は表示名の欄なので数えない
FORBIDDEN = ("company", "employer", "client", "customer", "person", "project", "case", "mail", "phone")
FAKE = "FAKE-会社X"


def _objects(schema, path="$"):
    if schema.get("type") == "object":
        yield path, schema
        for k, sub in schema.get("properties", {}).items():
            yield from _objects(sub, f"{path}.{k}")
    elif schema.get("type") == "array":
        yield from _objects(schema["items"], f"{path}[]")


def _field_names(schema):
    return [k for _, o in _objects(schema) for k in o.get("properties", {})]


class Tc032DeveloperSchema(unittest.TestCase):
    def setUp(self):
        self.schema = load(SCHEMA)

    def test_tc032_no_company_customer_person_or_project_field(self):
        names = _field_names(self.schema)
        for n in names:
            for bad in FORBIDDEN:
                self.assertNotIn(bad, n.lower(), n)
        # `name` は頂の表示名の欄だけ（個人名の欄を入れ子に足さない）
        self.assertEqual(names.count("name"), 1)
        self.assertIn("name", self.schema["properties"])

    def test_tc032_contacts_is_a_single_top_level_field(self):
        # 連絡先は頂の `contacts` の 1 件だけ（入れ子に足さない）。https のリンクだけ（ADR 0010）
        self.assertIn("contacts", self.schema["properties"])
        self.assertEqual(_field_names(self.schema).count("contacts"), 1)
        self.assertEqual(sorted(self.schema["properties"]["contacts"]["items"]["properties"]), ["label", "url"])

    def test_tc032_every_object_rejects_unknown_fields(self):
        objs = list(_objects(self.schema))
        self.assertGreaterEqual(len(objs), 6)
        for path, o in objs:
            self.assertIs(o.get("additionalProperties"), False, path)

    def test_tc032_experience_has_scope_tech_scale_and_result_all_required(self):
        item = self.schema["properties"]["experience"]["items"]
        for k in ("scope", "tech", "scale", "result"):
            self.assertIn(k, item["properties"])
            self.assertIn(k, item["required"])

    def _fails(self, edit, expected):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        v = load(d / "developer.json")
        edit(v)
        dump(d / "developer.json", v)
        code, err = run_verify(d)
        self.assertEqual(code, 1)
        self.assertIn(expected, err)
        self.assertNotIn(FAKE, err)

    def test_tc032_company_field_added_to_top_fails(self):
        self._fails(lambda v: v.update(company=FAKE), "developer.json: $: スキーマ")

    def test_tc032_company_field_added_to_experience_fails(self):
        self._fails(lambda v: v["experience"][0].update(company=FAKE), "developer.json: $.experience[0]: スキーマ")


if __name__ == "__main__":
    unittest.main()
