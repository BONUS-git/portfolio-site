import unittest

from tests.support import ROOT, CONTENT, SECTIONS, dump, load, run_verify, temp_content
from tools.verify import rules_c4_c6 as rules
from tools.verify.check_c4_c6 import _strings

# 偽の値は文字列をつないで組み立てる
FAKE_TICKET = "AB" + "C-123"
FAKE_PORTS = (
    "d" + "b:5432",
    "ra" + "tio:10",
    "db.example.in" + "valid:5432",
    "local" + "host:8080",
    "://cache" + "host:11211",
)


def _scan_targets():
    """(名前, 文字列) を返す。名前はファイル名だけ（値は出さない）。"""
    for name in SECTIONS:
        for _, s in _strings(load(CONTENT / f"{name}.json")):
            yield f"{name}.json", s
    for p in sorted((CONTENT / "text").rglob("*")):
        if p.is_file():
            yield p.name, p.read_text(encoding="utf-8")
    for p in sorted((ROOT / "templates").rglob("*")):
        if p.is_file():
            if p.suffix == ".json":
                for _, s in _strings(load(p)):
                    yield p.name, s
            else:
                yield p.name, p.read_text(encoding="utf-8")
    for p in sorted((ROOT / "assets").glob("*.css")):
        yield p.name, p.read_text(encoding="utf-8")


class Tc056C5C6FalsePositives(unittest.TestCase):
    def test_tc056_content_and_templates_pass_c5_c6(self):
        # 公開前検証が C5・C6 をかける場所（content/ の文字列・content/text/）と、テンプレート・CSS
        count = 0
        for name, text in _scan_targets():
            count += 1
            self.assertEqual(rules.find_c5(text), [], f"{name}: C5")
            self.assertEqual(rules.find_c6(text), [], f"{name}: C6")
        self.assertGreater(count, 0)

    def test_tc056_real_forms_still_fail(self):
        self.assertTrue(rules.find_c5("前置き " + FAKE_TICKET + " 後ろ"))
        for i, fake in enumerate(FAKE_PORTS):
            with self.subTest(n=i):
                self.assertTrue(rules.find_c6("前置き " + fake + " 後ろ"))

    def test_tc056_verify_entry_passes_clean_and_fails_port(self):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        p = d / "developer.json"
        v = load(p)
        v["strengths"][0] = "進捗の棒を 40 パーセントまで伸ばした"
        dump(p, v)
        self.assertEqual(run_verify(d), (0, ""))
        fake = FAKE_PORTS[0]
        v["strengths"][0] = "前置き " + fake + " 後ろ"
        dump(p, v)
        code, err = run_verify(d)
        self.assertEqual(code, 1)
        self.assertTrue(any(l.endswith("developer.json: $.strengths[0]: C6") for l in err.splitlines()), err)
        self.assertNotIn(fake, err)


if __name__ == "__main__":
    unittest.main()
