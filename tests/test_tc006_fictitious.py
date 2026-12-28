import re
import unittest
from urllib.parse import urlsplit

from tests.support import CONTENT, SAMPLE, SCHEMA, load

_URL = re.compile(r"https?://[^\s)\"'>\]]+")
_EMAIL = re.compile(r"[^\s@]+@[^\s@]+")
_FORBIDDEN_KEYS = ("email", "mail", "phone", "tel", "company", "employer", "customer", "client", "address", "account")
_PRIVATE_WORDS = ("給料", "給与", "年収", "月収", "収入", "報酬", "賞与", "家族", "住所", "住まい", "健康", "病院", "契約",
                  "salary", "unlocked")
_AMOUNT = (re.compile(r"\d[\d,]*\s*円"), re.compile(r"[¥￥$]\s*\d"))
_ABS_PATH = ("/Us" + "ers/", "/ho" + "me/", "/ro" + "ot/", ":\\")


def find_private(text):
    """私生活・金額・絶対パスの語が当たったら、その種類の一覧を返す（当たった語は返さない）。"""
    low = text.lower()
    hits = []
    if any(w.lower() in low for w in _PRIVATE_WORDS):
        hits.append("private-word")
    if any(r.search(text) for r in _AMOUNT):
        hits.append("amount")
    if any(p in text for p in _ABS_PATH):
        hits.append("absolute-path")
    return hits


def _walk(v, keys, strings):
    if isinstance(v, str):
        strings.append(v)
    elif isinstance(v, dict):
        for k, x in v.items():
            keys.append(k)
            _walk(x, keys, strings)
    elif isinstance(v, list):
        for x in v:
            _walk(x, keys, strings)


def _all_content(root):
    keys, strings = [], []
    for p in sorted(root.glob("*.json")):
        _walk(load(p), keys, strings)
    for p in sorted((root / "text").glob("*.md")):
        strings.append(p.read_text(encoding="utf-8"))
    return keys, strings


def _url_keys(v, found, path="$"):
    """入れ子を含め、url・link・href を含むキーの場所を集める。"""
    if isinstance(v, dict):
        for k, x in v.items():
            if any(w in k.lower() for w in ("url", "link", "href")):
                found.append(f"{path}.{k}")
            _url_keys(x, found, f"{path}.{k}")
    elif isinstance(v, list):
        for x in v:
            _url_keys(x, found, f"{path}[]")


class Tc006Fictitious(unittest.TestCase):
    def test_tc006_urls_use_only_example_invalid(self):
        _, strings = _all_content(SAMPLE)
        for s in strings:
            for u in _URL.findall(s):
                self.assertEqual(urlsplit(u).hostname, "example.invalid")

    def test_tc006_project_names_are_project_a_form(self):
        for p in load(SAMPLE / "development.json")["projects"]:
            self.assertRegex(p["name"], r"^プロジェクト [A-Z]$")

    def test_tc006_no_contact_or_identity_fields(self):
        for root in (SAMPLE, CONTENT):
            with self.subTest(root=root.name):
                keys, strings = _all_content(root)
                for k in keys:
                    for bad in _FORBIDDEN_KEYS:
                        self.assertNotIn(bad, k.lower())
                for s in strings:
                    self.assertIsNone(_EMAIL.search(s))

    def test_tc006_no_private_life_money_or_name_origin_words(self):
        for root in (SAMPLE, CONTENT):
            with self.subTest(root=root.name):
                _, strings = _all_content(root)
                for s in strings:
                    self.assertEqual(find_private(s), [])

    def test_tc006_development_has_no_url_field(self):
        found = []
        _url_keys(load(CONTENT / "development.json"), found)
        self.assertEqual(found, [])
        found = []
        _url_keys(load(SCHEMA / "development.schema.json").get("properties", {}), found)
        self.assertEqual(found, [])

    def test_tc006_private_word_check_finds_words(self):
        self.assertEqual(find_private("月収の話"), ["private-word"])
        self.assertEqual(find_private("費用は 1,234 円"), ["amount"])
        self.assertEqual(find_private("$12"), ["amount"])
        self.assertEqual(find_private("see " + "/Us" + "ers" + "/x/y"), ["absolute-path"])
        self.assertEqual(find_private("C:\\work"), ["absolute-path"])
        self.assertEqual(find_private("Salary"), ["private-word"])
        self.assertEqual(find_private("役割と機能と開発の進め方（架空）"), [])


if __name__ == "__main__":
    unittest.main()
