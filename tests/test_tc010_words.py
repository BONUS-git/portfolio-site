import unittest

from tests.support import CONTENT, FAKE_LIST, dump, load, run_verify, temp_content


def fake_words():
    lines = FAKE_LIST.read_text(encoding="utf-8").splitlines()
    return [l.strip() for l in lines if l.strip() and not l.startswith("#")]


class Tc010Words(unittest.TestCase):
    def setUp(self):
        self.dir, cleanup = temp_content()
        self.addCleanup(cleanup)

    def _tagline(self, value):
        p = self.dir / "overview.json"
        v = load(p)
        v["tagline"] = value
        dump(p, v)

    def test_tc010_sample_passes(self):
        code, err = run_verify(CONTENT)
        self.assertEqual((code, err), (0, ""))

    def test_tc010_list_words_fail_with_c3_and_are_not_printed(self):
        words = fake_words()
        self.assertTrue(words)
        for word in words:
            with self.subTest(word=word):
                self._tagline("前置き" + word + "後ろ")
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertTrue(any(l.endswith("overview.json: $.tagline: C3") for l in err.splitlines()), err)
                self.assertNotIn(word, err)

    def test_tc010_fullwidth_and_case_variants_fail(self):
        # 全角・大文字小文字の違い（NFKC と casefold）
        for variant in ("ＦＡＫＥ－案件Ｚ", "fake-案件z", "Fake-顧客x社"):
            with self.subTest(variant=variant):
                self._tagline(variant)
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertIn("overview.json: $.tagline: C3", err)
                self.assertNotIn(variant, err)

    def test_tc010_word_in_markdown_text_fails(self):
        p = self.dir / "text" / "overview-concept.md"
        word = fake_words()[0]
        p.write_text(p.read_text(encoding="utf-8") + "\n" + word + "\n", encoding="utf-8")
        code, err = run_verify(self.dir)
        self.assertEqual(code, 1)
        self.assertTrue(any(l.endswith("overview-concept.md: $: C3") for l in err.splitlines()), err)
        self.assertNotIn(word, err)


if __name__ == "__main__":
    unittest.main()
