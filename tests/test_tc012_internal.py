import unittest

from tests.support import CONTENT, dump, load, run_verify, temp_content

# 偽の値は文字列をつないで組み立てる（PS-033 の点検がこのファイル自身に当たらないように）
FAKES = {
    "internal-url": "https://" + "internal.example" + ".invalid/wiki",
    "internal-suffix": "build-" + "host.example" + ".internal",
    "localhost": "local" + "host",
    "dotless-url": "http://" + "buildserver" + "/status",
    "private-10": "10." + "20.30.40",
    "private-172": "172." + "16.0.5",
    "private-192": "192." + "168.1.10",
    "loopback": "127." + "0.0.1",
    "link-local": "169." + "254.10.20",
    "ipv6-ula": "fd12" + ":3456:789a::1",
    "ipv6-loopback": ":" + ":1",
    "home-mac": "/Users" + "/fakeuser/work/app",
    "home-linux": "/home" + "/fakeuser/app",
    "file-url-linux": "file://" + "/home" + "/fakeuser/doc.pdf",
    "file-url-mac": "file://" + "/Users" + "/fakeuser/doc.pdf",
    "home-root": "/ro" + "ot/.cache",
    "home-windows": "C:" + "\\Users" + "\\fakeuser\\app",
}
OK_TEXTS = (
    "公開用の説明です。https://example.invalid/home/page と https://example.invalid/Users/list は外の URL の経路。",
    "版 3.12 と 2000-01 と T09:00:00+09:00 の書き方。",
    "ホームページ（home）とユーザー（users）の話。",
)


def _has(err, suffix):
    return any(line.endswith(suffix) for line in err.splitlines())


class Tc012Internal(unittest.TestCase):
    def setUp(self):
        self.dir, cleanup = temp_content()
        self.addCleanup(cleanup)

    def test_tc012_sample_passes(self):
        code, err = run_verify(CONTENT)
        self.assertEqual((code, err), (0, ""))

    def test_tc012_fake_internal_values_in_json_fail_with_c4(self):
        p = self.dir / "developer.json"
        original = load(p)
        for name, fake in FAKES.items():
            with self.subTest(name=name):
                v = load(p)
                v["experience"][0] = "前置き " + fake + " 後ろ"
                dump(p, v)
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertTrue(_has(err, "developer.json: $.experience[0]: C4"), err)
                self.assertNotIn(fake, err)
                dump(p, original)

    def test_tc012_fake_internal_value_in_markdown_text_fails_with_c4(self):
        p = self.dir / "text" / "overview-concept.md"
        original = p.read_text(encoding="utf-8")
        for name in ("internal-url", "home-mac", "private-192"):
            with self.subTest(name=name):
                p.write_text(original + "\n" + FAKES[name] + "\n", encoding="utf-8")
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertTrue(_has(err, "overview-concept.md: $: C4"), err)
                self.assertNotIn(FAKES[name], err)

    def test_tc012_fake_values_next_to_japanese_text_fail_with_c4(self):
        # 日本語の文字・全角のコロンに空白なしで接した値も当たる
        fakes = (
            "パスは" + "/Users" + "/fakeuser/app",
            "場所：" + "/home" + "/fakeuser",
            "パスは" + "C:" + "\\Users" + "\\fakeuser",
            "接続先は" + "build-host.example" + ".internalです",
            "宛先は" + "10." + "20.30.40です",
        )
        p = self.dir / "developer.json"
        original = load(p)
        for fake in fakes:
            with self.subTest(fake=fake):
                v = load(p)
                v["experience"][0] = fake
                dump(p, v)
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertTrue(_has(err, "developer.json: $.experience[0]: C4"), err)
                self.assertNotIn(fake, err)
                dump(p, original)

    def test_tc012_ordinary_text_passes(self):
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
