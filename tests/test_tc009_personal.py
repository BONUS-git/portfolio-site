import unittest

from tests.support import CONTENT, dump, load, run_verify, temp_content
from tools.verify.rules import find_personal

# 偽の値は文字列をつないで組み立てる
FAKES = {
    "email": "fake.user" + "@" + "example.invalid",
    "phone-hyphen": "03" + "-" + "0000" + "-" + "0000",
    "phone-intl": "+81" + "-3-" + "0000" + "-" + "0000",
    "phone-mobile": "090" + "00000000",
}


class Tc009Personal(unittest.TestCase):
    def setUp(self):
        self.dir, cleanup = temp_content()
        self.addCleanup(cleanup)

    def test_tc009_sample_passes(self):
        code, err = run_verify(CONTENT)
        self.assertEqual((code, err), (0, ""))

    def test_tc009_fake_personal_values_fail_with_c2(self):
        p = self.dir / "developer.json"
        original = load(p)
        for name, fake in FAKES.items():
            with self.subTest(name=name):
                v = load(p)
                v["experience"][0] = "連絡先 " + fake + " まで"
                dump(p, v)
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertTrue(
                    any(l.endswith("developer.json: $.experience[0]: C2") for l in err.splitlines()), err)
                self.assertNotIn(fake, err)
                dump(p, original)

    def test_tc009_date_and_url_are_not_personal(self):
        p = self.dir / "developer.json"
        v = load(p)
        v["experience"][0] = "2026-12-16 https://example.invalid/fake/page 12 画面・34 本"
        dump(p, v)
        self.assertEqual(run_verify(self.dir), (0, ""))
        self.assertEqual(find_personal("2026-12-16 https://example.invalid/fake"), [])

    def test_tc009_fake_personal_value_in_markdown_text_fails_with_c2(self):
        p = self.dir / "text" / "architecture-summary.md"
        p.write_text(p.read_text(encoding="utf-8") + "\n" + FAKES["email"] + "\n", encoding="utf-8")
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertTrue(any(l.endswith("architecture-summary.md: $: C2") for l in err.splitlines()), err)
        self.assertNotIn(FAKES["email"], err)


if __name__ == "__main__":
    unittest.main()
