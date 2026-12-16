import unittest

from tools.verify.rules import find_credentials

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


class Tc055FindCredentials(unittest.TestCase):
    def test_tc055_find_credentials_returns_ranges_only(self):
        for name, fake in FAKES.items():
            with self.subTest(name=name):
                spans = find_credentials("前置き " + fake)
                self.assertTrue(spans)
                for s in spans:
                    self.assertIsInstance(s, tuple)
                    self.assertEqual(len(s), 2)
                    self.assertTrue(all(isinstance(i, int) for i in s))

    def test_tc055_ordinary_sentences_are_not_credentials(self):
        for text in (
            "架空の経歴: 検証つきの自動開発（架空）",
            "risk-management の経験",
            "task-runner12 を作った",
            "password: 必須項目です",
            "パスワード: 必須",
            "token: required",
            "Skills: risk-management, task-runner12",
        ):
            with self.subTest(text=text):
                self.assertEqual(find_credentials(text), [])


if __name__ == "__main__":
    unittest.main()
