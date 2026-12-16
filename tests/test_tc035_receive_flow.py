"""更新の受け取りの一続き（TC-035）: 公開前検証 → ページの生成 → 更新履歴への記録。通らない更新は反映されない。"""
import re
import unittest

from tests.support import TempBuildTree, dump, load

STAGES = ("build: 版の点検", "build: 公開前検証", "build: ページの生成", "build: ビルドの結果の検査", "build: ok")
FAKE_CREDENTIAL = "AKIA" + "FAKE" * 4
NEW_SENTENCE = "架空の受け取りの更新で変えた強み"
NEW_AT = "2026-12-16T12:00:00+09:00"
NEW_SUMMARY = "架空の受け取りの更新"


def new_record(**over):
    r = {"at": NEW_AT, "section": "developer", "summary": NEW_SUMMARY, "verification": "passed"}
    r.update(over)
    return r


class Tc035ReceiveFlow(unittest.TestCase):
    def setUp(self):
        self.tree = TempBuildTree()
        self.addCleanup(self.tree.cleanup)
        self.dist = self.tree.root / "dist"

    def _page(self, name):
        return (self.dist / name).read_text(encoding="utf-8")

    def _append(self, record, strength=None):
        """updates.json の末尾に 1 件を足し、strength があれば developer.json の強みの 1 つ目を変える。"""
        content = self.tree.root / "content"
        records = load(content / "updates.json")
        records.append(record)
        dump(content / "updates.json", records)
        if strength is not None:
            dev = load(content / "developer.json")
            dev["strengths"][0] = strength
            dump(content / "developer.json", dev)

    def _assert_not_reflected(self, code, err, *secrets):
        self.assertNotEqual(code, 0, err)
        self.assertFalse(self.dist.exists(), "dist/ が残った")
        self.assertNotIn("build: ページの生成", err)
        self.assertNotIn("build: ok", err)
        for s in (FAKE_CREDENTIAL, NEW_SUMMARY, *secrets):
            self.assertNotIn(s, err)

    def test_tc035_valid_update_flows_to_history_and_last_updated(self):
        code, err = self.tree.build()
        self.assertEqual(code, 0, err)
        self.assertIn("2026-01-05 09:00", self._page("updates.html"))
        self.assertNotIn(NEW_SUMMARY, self._page("updates.html"))

        self._append(new_record(), strength=NEW_SENTENCE)
        code, err = self.tree.build()
        self.assertEqual(code, 0, err)
        marks = [line for line in err.splitlines() if line.startswith("build: ")]
        self.assertEqual(marks, list(STAGES))

        self.assertIn(NEW_SENTENCE, self._page("developer.html"))
        up = self._page("updates.html")
        first = re.findall(r'<li><time datetime="([^"]+)">', re.search(r'<ol class="ulist">(.*?)</ol>', up, re.S).group(1))
        self.assertEqual(first[0], NEW_AT)
        self.assertIn('<p class="last">最終更新 <strong><time datetime="%s">2026-12-16 12:00</time></strong>' % NEW_AT, up)
        self.assertIn(NEW_SUMMARY, up)
        index = self._page("index.html")
        self.assertIn('<div><dt>最終更新</dt><dd><time datetime="%s">2026-12-16 12:00</time></dd></div>' % NEW_AT, index)
        rail = re.search(r'<ol class="rail-list">(.*?)</ol>', index, re.S).group(1)
        self.assertEqual(re.findall(r'<time datetime="([^"]+)">', rail)[0], NEW_AT)

    def test_tc035_fake_credential_in_section_is_not_reflected(self):
        code, err = self.tree.build()  # 先に dist/ を作っておく
        self.assertEqual(code, 0, err)
        self.assertTrue(self.dist.exists())

        self._append(new_record(), strength="連絡用の値 " + FAKE_CREDENTIAL + " です")
        code, err = self.tree.build()
        self._assert_not_reflected(code, err)
        self.assertIn("build: 公開前検証", err)
        self.assertIn("developer.json: $.strengths[0]: C1", err)

    def test_tc035_fake_credential_in_update_summary_is_not_reflected(self):
        code, err = self.tree.build()
        self.assertEqual(code, 0, err)

        self._append(new_record(summary="要約 " + FAKE_CREDENTIAL))
        code, err = self.tree.build()
        self._assert_not_reflected(code, err)
        self.assertIn("updates.json: $[5].summary: C1", err)

    def test_tc035_record_without_passed_is_not_reflected(self):
        code, err = self.tree.build()
        self.assertEqual(code, 0, err)

        self._append(new_record(verification="pending"))
        code, err = self.tree.build()
        self._assert_not_reflected(code, err)
        self.assertIn("updates.json: $[5].verification", err)


if __name__ == "__main__":
    unittest.main()
