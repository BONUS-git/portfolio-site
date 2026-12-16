import unittest

from tools.verify.rules_c4_c6 import find_home_paths

# 偽の値は文字列をつないで組み立てる（PS-033 の点検がこのファイル自身に当たらないように）
FAKE_NAME = "fake" + "user"
FAKES = {
    "mac": "/" + "Users" + "/" + FAKE_NAME + "/work",
    "linux": "/" + "home" + "/" + FAKE_NAME + "/work",
    "root": "/" + "root",
    "windows": "C:" + "\\" + "Users" + "\\" + FAKE_NAME,
    "file-url": "file://" + "/" + "home" + "/" + FAKE_NAME + "/x",
}


class Tc054FindHomePaths(unittest.TestCase):
    def test_tc054_find_home_paths_returns_ranges_only(self):
        for name, fake in FAKES.items():
            with self.subTest(name=name):
                spans = find_home_paths("前置き " + fake)
                self.assertTrue(spans)
                for s in spans:
                    self.assertIsInstance(s, tuple)
                    self.assertEqual(len(s), 2)
                    self.assertTrue(all(isinstance(i, int) for i in s))
                    self.assertLess(s[0], s[1])

    def test_tc054_any_string_not_only_content(self):
        # `content/` の項目でない文字列（シェルの行・文書の一文・複数行）でも当たる
        for text in (
            "cd " + FAKES["linux"] + " && ls",
            "- 置き場: `" + FAKES["mac"] + "`\n次の行",
            "path=" + FAKES["windows"],
        ):
            with self.subTest(text=text):
                self.assertTrue(find_home_paths(text))

    def test_tc054_clean_strings_return_empty(self):
        for text in (
            "架空の経歴: 検証つきの自動開発（架空）",
            "https://example.invalid/home/page",
            "相対パス tools/verify/rules.py",
            "~/work と ./home/x",
            "",
        ):
            with self.subTest(text=text):
                self.assertEqual(find_home_paths(text), [])


if __name__ == "__main__":
    unittest.main()
