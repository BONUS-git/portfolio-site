import unittest

from tests.support import CONTENT, dump, load, run_verify, temp_content

# 偽の値は文字列をつないで組み立てる
FAKES = {
    "host-port": "db.example" + ".invalid:5432",
    "localhost-port": "local" + "host:8080",
    "ip-port": "203.0.113" + ".9:6379",
    "dotless-url-port": "http://" + "cachehost" + ":11211/x",
    "dotless-host-port": "d" + "b:5432",
    "yaml-port-line": "po" + "rt: 5432",
    "env-assign": "DB_HO" + "ST=db.example.invalid",
    "ini-section": "[data" + "base]",
    "yaml-block": "```" + "yaml",
    "etc-path": "/et" + "c/app/app.conf",
    "name-slash-version": "fakedb" + "/14.2.1",
    "name-at-version": "fakequeue" + "@3.8",
    "name-three-part": "fakeproxy " + "1.25.3",
}
OK_TEXTS = (
    "言語 A 3.12 と HTTP/1.1 の話。時刻は T09:00:00+09:00、期間は 2000-01。",
    "ホスト名とポートの説明は書かない。役割の名前で書く。",
    "例: https://example.invalid/development を開く。",
)


def _has(err, suffix):
    return any(line.endswith(suffix) for line in err.splitlines())


class Tc014Config(unittest.TestCase):
    def setUp(self):
        self.dir, cleanup = temp_content()
        self.addCleanup(cleanup)

    def test_tc014_sample_passes(self):
        code, err = run_verify(CONTENT)
        self.assertEqual((code, err), (0, ""))

    def test_tc014_fake_config_details_in_json_fail_with_c6(self):
        p = self.dir / "architecture.json"
        original = load(p)
        for name, fake in FAKES.items():
            with self.subTest(name=name):
                v = load(p)
                v["components"][0]["description"] = "前置き\n" + fake + "\n後ろ"
                dump(p, v)
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertTrue(_has(err, "architecture.json: $.components[0].description: C6"), err)
                self.assertNotIn(fake, err)
                dump(p, original)

    def test_tc014_fake_config_detail_in_markdown_text_fails_with_c6(self):
        p = self.dir / "text" / "overview-concept.md"
        original = p.read_text(encoding="utf-8")
        for name in ("host-port", "env-assign", "name-slash-version"):
            with self.subTest(name=name):
                p.write_text(original + "\n" + FAKES[name] + "\n", encoding="utf-8")
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertTrue(_has(err, "overview-concept.md: $: C6"), err)
                self.assertNotIn(FAKES[name], err)

    def test_tc014_fake_values_next_to_japanese_text_fail_with_c6(self):
        fakes = (
            "接続先は" + "db.example" + ".invalid:5432です",
            "構成は" + "fakedb" + "/14.2.1です",
        )
        p = self.dir / "architecture.json"
        original = load(p)
        for fake in fakes:
            with self.subTest(fake=fake):
                v = load(p)
                v["components"][0]["description"] = fake
                dump(p, v)
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertTrue(_has(err, "architecture.json: $.components[0].description: C6"), err)
                self.assertNotIn(fake, err)
                dump(p, original)

    def test_tc014_ordinary_text_passes(self):
        p = self.dir / "developer.json"
        for text in OK_TEXTS:
            with self.subTest(text=text):
                v = load(p)
                v["experience"][0] = text
                dump(p, v)
                code, err = run_verify(self.dir)
                self.assertEqual((code, err), (0, ""))


if __name__ == "__main__":
    unittest.main()
