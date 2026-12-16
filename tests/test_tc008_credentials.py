import unittest

from tests.support import CONTENT, dump, load, run_verify, temp_content

# 偽の値は文字列をつないで組み立てる（PS-033 の点検がこのファイル自身に当たらないように）
FAKES = {
    "aws": "AKIA" + "FAKE" * 4,
    "private-key": "-----BEGIN " + "PRIVATE KEY-----",
    "assign": "password" + "=" + "FAKE-0000",
    "bearer": "Bearer " + "FAKE" * 6,
    "url": "https://" + "fakeuser" + ":" + "fakepass" + "@" + "host.invalid/x",
    "github": "ghp_" + "FAKE" * 3,
    "ja-assign": "パスワード" + "：" + "FAKE-0000",
}


class Tc008Credentials(unittest.TestCase):
    def setUp(self):
        self.dir, cleanup = temp_content()
        self.addCleanup(cleanup)

    def test_tc008_sample_passes(self):
        code, err = run_verify(CONTENT)
        self.assertEqual((code, err), (0, ""))

    def test_tc008_fake_credentials_in_json_fail_with_c1(self):
        p = self.dir / "developer.json"
        original = load(p)
        for name, fake in FAKES.items():
            with self.subTest(name=name):
                v = load(p)
                v["experience"][0] = "前置き " + fake + " 後ろ"
                dump(p, v)
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertTrue(
                    any(l.endswith("developer.json: $.experience[0]: C1") for l in err.splitlines()), err)
                self.assertNotIn(fake, err)
                dump(p, original)

    def test_tc008_fake_credential_in_markdown_text_fails_with_c1(self):
        p = self.dir / "text" / "overview-concept.md"
        p.write_text(p.read_text(encoding="utf-8") + "\n" + FAKES["aws"] + "\n", encoding="utf-8")
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertTrue(any(l.endswith("overview-concept.md: $: C1") for l in err.splitlines()), err)
        self.assertNotIn(FAKES["aws"], err)

if __name__ == "__main__":
    unittest.main()
