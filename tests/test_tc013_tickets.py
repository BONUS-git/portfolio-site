import unittest

from tests.support import CONTENT, dump, load, run_verify, temp_content

# 偽の値は文字列をつないで組み立てる
FAKE_IDS = {
    "id": "AB" + "C-123",
    "id-long": "PROJ" + "-4567",
}
FAKE_COPIES = {
    "checkbox": "- [" + " ] 受け入れの項目",
    "checked": "* [" + "x] 済んだ項目",
    "status-ja": "状" + "態: open",
    "status-en": "Sta" + "tus: In Progress",
    "heading": "## 受け入れ" + "確認",
}
OK_TEXTS = (
    "文字コードは UTF-8、ハッシュは SHA-256。偽の印は FAKE-1234。",
    "期間は 2000-01 から。指標は metric-latency-p95。",
    "段の名前 M1-3 と Q2-1 は、チケットの ID に数えない。",
    "状態の説明を文の途中で書く。確認の項目は箇条書きにしない。",
)


def _has(err, suffix):
    return any(line.endswith(suffix) for line in err.splitlines())


class Tc013Tickets(unittest.TestCase):
    def setUp(self):
        self.dir, cleanup = temp_content()
        self.addCleanup(cleanup)

    def test_tc013_sample_passes(self):
        code, err = run_verify(CONTENT)
        self.assertEqual((code, err), (0, ""))

    def test_tc013_fake_ticket_ids_in_json_fail_with_c5(self):
        p = self.dir / "developer.json"
        original = load(p)
        for name, fake in FAKE_IDS.items():
            with self.subTest(name=name):
                v = load(p)
                v["experience"][0] = "前置き " + fake + " 後ろ"
                dump(p, v)
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertTrue(_has(err, "developer.json: $.experience[0]: C5"), err)
                self.assertNotIn(fake, err)
                dump(p, original)

    def test_tc013_fake_ticket_copies_in_json_fail_with_c5(self):
        p = self.dir / "development.json"
        original = load(p)
        first = "projects"
        # FR-011: 公開用の要約の欄でない欄（`name`）で失敗する。要約の欄（`summary`）も断る（FR-011 より厳しい。api.md 3.2）
        for field in ("name", "summary"):
            for name, fake in FAKE_COPIES.items():
                with self.subTest(field=field, name=name):
                    v = load(p)
                    v[first][0][field] = "前置き。\n" + fake + "\n続き。"
                    dump(p, v)
                    code, err = run_verify(self.dir)
                    self.assertEqual(code, 1)
                    self.assertTrue(_has(err, f"development.json: $.{first}[0].{field}: C5"), err)
                    self.assertNotIn(fake, err)
                    dump(p, original)

    def test_tc013_fake_ticket_copy_in_markdown_text_fails_with_c5(self):
        p = self.dir / "text" / "overview-concept.md"
        original = p.read_text(encoding="utf-8")
        for name in ("checkbox", "status-ja", "heading"):
            with self.subTest(name=name):
                p.write_text(original + "\n" + FAKE_COPIES[name] + "\n", encoding="utf-8")
                code, err = run_verify(self.dir)
                self.assertEqual(code, 1)
                self.assertTrue(_has(err, "overview-concept.md: $: C5"), err)
                self.assertNotIn(FAKE_COPIES[name], err)

    def test_tc013_ordinary_text_passes(self):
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
