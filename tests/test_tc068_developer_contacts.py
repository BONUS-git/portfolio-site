import unittest

from tests.support import CONTENT, SAMPLE, dump, load, run_verify, temp_content

# 偽の値は文字列をつないで組み立てる
BAD_URLS = {
    "mailto": "mailto:" + "fake.user" + "@" + "example.invalid",
    "tel": "tel:" + "+81" + "-3-" + "0000" + "-" + "0000",
    "http": "http://" + "example.invalid/contact",
    "javascript": "javascript:" + "alert(1)",
}
FAKE_LABEL = "FAKE-contact" + "@" + "example.invalid"


class Tc068DeveloperContacts(unittest.TestCase):
    def setUp(self):
        self.dir, cleanup = temp_content()
        self.addCleanup(cleanup)
        self.path = self.dir / "developer.json"

    def _edit(self, edit):
        v = load(self.path)
        edit(v)
        dump(self.path, v)
        return run_verify(self.dir)

    def test_tc068_sample_contact_passes(self):
        self.assertEqual(run_verify(SAMPLE), (0, ""))
        contacts = load(SAMPLE / "developer.json")["contacts"]
        self.assertEqual(contacts, [{"label": "連絡用のページ", "url": "https://example.invalid/contact"}])
        self.assertEqual(run_verify(CONTENT), (0, ""))
        self.assertGreaterEqual(len(load(CONTENT / "developer.json")["contacts"]), 1)

    def test_tc068_two_contacts_pass(self):
        code, err = self._edit(lambda v: v["contacts"].append(
            {"label": "別の連絡用のページ", "url": "https://example.invalid/contact-2"}))
        self.assertEqual((code, err), (0, ""))

    def test_tc068_non_https_url_fails_schema(self):
        for name, bad in BAD_URLS.items():
            with self.subTest(name=name):
                code, err = self._edit(lambda v: v["contacts"][0].update(url=bad))
                self.assertEqual(code, 1)
                self.assertIn("developer.json: $.contacts[0].url: スキーマ", err)
                self.assertNotIn(bad, err)

    def test_tc068_missing_contacts_fails_schema(self):
        code, err = self._edit(lambda v: v.pop("contacts"))
        self.assertEqual(code, 1)
        self.assertIn("developer.json: $: スキーマ", err)

    def test_tc068_empty_contacts_fails_schema(self):
        code, err = self._edit(lambda v: v.update(contacts=[]))
        self.assertEqual(code, 1)
        self.assertIn("developer.json: $.contacts: スキーマ", err)

    def test_tc068_email_shaped_label_fails_c2(self):
        code, err = self._edit(lambda v: v["contacts"][0].update(label=FAKE_LABEL))
        self.assertEqual(code, 1)
        self.assertTrue(any(l.endswith("developer.json: $.contacts[0].label: C2") for l in err.splitlines()), err)
        self.assertNotIn(FAKE_LABEL, err)


if __name__ == "__main__":
    unittest.main()
