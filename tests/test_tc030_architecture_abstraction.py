import re
import unittest

from tests.support import CONTENT, SAMPLE, TempBuildTree, build_pages, dump, load
from tools.build.architecture import foreign_words

# 偽の値は文字列をつないで組み立てる（実在の名前は使わない）
FAKE_HOST = "db.example" + ".internal"  # C4: 内部のホスト名
FAKE_PORT = "db.example" + ".invalid:5432"  # C6: ポート番号つきの接続先
FAKE_PRODUCT = "FAKE" + "-Hostly"  # 外部の製品名の疑いの偽の語
FIELDS = (
    ("components", lambda v, x: v["components"][0].update(description=x), "$.components[0].description"),
    ("technologies", lambda v, x: v["technologies"].__setitem__(0, x), "$.technologies[0]"),
    ("boundary", lambda v, x: v["boundary"]["human"].__setitem__(0, x), "$.boundary.human[0]"),
    ("decisions", lambda v, x: v["decisions"][0].update(reason=x), "$.decisions[0].reason"),
)
TEXT = re.compile(r"<[^>]*>")


class Tc030ArchitectureAbstraction(unittest.TestCase):
    def setUp(self):
        self.tree = TempBuildTree()
        self.addCleanup(self.tree.cleanup)

    def _edit(self, edit):
        p = self.tree.root / "content" / "architecture.json"
        v = load(p)
        edit(v)
        dump(p, v)

    def _assert_failed_without_dist(self, code, err):
        self.assertNotEqual(code, 0, err)
        self.assertFalse((self.tree.root / "dist").exists(), "dist/ が残った")
        self.assertNotIn("build: ok", err)

    def test_tc030_internal_host_and_port_in_four_fields_fail_build_without_dist(self):
        for fake, rule in ((FAKE_HOST, "C4"), (FAKE_PORT, "C6")):
            for name, edit, path in FIELDS:
                with self.subTest(rule=rule, field=name):
                    self.tree.write("content/architecture.json", (SAMPLE / "architecture.json").read_bytes())
                    self._edit(lambda v: edit(v, "前置き " + fake + " 後ろ"))
                    code, err = self.tree.build()
                    self._assert_failed_without_dist(code, err)
                    self.assertIn(f"architecture.json: {path}: {rule}", err)
                    self.assertNotIn(fake, err)
                    self.assertNotIn("build: ページの生成", err)

    def test_tc030_sample_page_has_no_foreign_product_word(self):
        out, cleanup = build_pages(CONTENT)
        self.addCleanup(cleanup)
        page = (out / "architecture.html").read_text(encoding="utf-8")
        body = page.split('<main id="main" class="main">')[1].split("</main>")[0]
        text = TEXT.sub(" ", body.split("<section>", 1)[1])  # 見出し h1（ページの名前）は数えない
        self.assertIn("全体の構成", text)
        self.assertEqual(foreign_words(text), [])

    def test_tc030_counter_finds_fake_words_and_skips_allowed_ones(self):
        self.assertEqual(foreign_words("言語 A と BONUS・CI・JSON・Markdown・SVG"), [])
        self.assertEqual(foreign_words(FAKE_PRODUCT + " を使う"), ["FAKE", "Hostly"])
        self.assertEqual(foreign_words("[文字](https://example.invalid/page) と本文"), [])
        self.assertEqual(foreign_words("Hostly2 と fakeword"), ["Hostly2", "fakeword"])

    def test_tc030_fake_product_word_fails_generation_and_build_without_dist(self):
        fields = FIELDS + (
            ("flow", lambda v, x: v["flow"]["public"][0].update(sub=x[:14]), "$.flow.public[0].sub"),
            ("safety", lambda v, x: v["safety"].update(sandbox=x), "$.safety.sandbox"),
        )
        for name, edit, path in fields:
            with self.subTest(field=name):
                self.tree.write("content/architecture.json", (SAMPLE / "architecture.json").read_bytes())
                self._edit(lambda v: edit(v, "使う " + FAKE_PRODUCT))
                code, err = self.tree.build()
                self._assert_failed_without_dist(code, err)
                self.assertIn(f"architecture.json: {path}: 生成", err)
                self.assertNotIn("Hostly", err)
                self.assertIn("build: ページの生成", err)

    def test_tc030_fake_product_word_in_summary_fails_generation(self):
        p = self.tree.root / "content" / "text" / "architecture-summary.md"
        p.write_text(p.read_text(encoding="utf-8") + "\n" + FAKE_PRODUCT + " を使います。\n", encoding="utf-8")
        code, err = self.tree.build()
        self._assert_failed_without_dist(code, err)
        self.assertIn("architecture.json: $.summary_text: 生成", err)
        self.assertNotIn("Hostly", err)


if __name__ == "__main__":
    unittest.main()
