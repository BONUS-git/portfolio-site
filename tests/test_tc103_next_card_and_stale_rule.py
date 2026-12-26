"""TC-103: カードの「次の予定」と過ぎた予定の決まり（FR-058）。カードは `next` の先頭の行の文を出し、
生成は `when` が過ぎたかを確かめない。文書の節は TC-072 と同じ入口で点検する。"""
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT, build_pages, dump, run_dist, run_verify, temp_content
from tests.test_tc038_bonus_update_doc import run_check
from tests.test_tc100_history_kinds import PROJECT, fake_development

DOC = ROOT / "docs" / "bonus-update.md"
HEADING = "## 過ぎた予定（Development）"
WORDS = ("next", "kind: done", "when", "FR-058")
EMPTY = "公開できる次の予定は、まだありません。"


def two_project_data():
    data = fake_development()
    data["projects"].append({"name": "架空の別の取り組み", "summary": "架空の概要です。", "status": "active", "progress": 10})
    data["history"].append({"date": "2026-12-05", "project": "架空の別の取り組み", "kind": "done", "title": "架空の作業"})
    data["next"] = [
        {"when": "2027-01 上旬", "project": PROJECT, "text": "先頭の予定（架空）"},
        {"when": "2027-01 中旬", "project": PROJECT, "text": "2 番目の予定（架空）"},
    ]  # 2 つ目のプロジェクトは next が 0 件
    return data


class Tc103NextCardAndStaleRule(unittest.TestCase):
    def _page(self, data):
        d, cleanup = temp_content()
        self.addCleanup(cleanup)
        dump(d / "development.json", data)
        self.assertEqual(run_verify(d), (0, ""))
        out, cleanup2 = build_pages(d)
        self.addCleanup(cleanup2)
        self.assertEqual(run_dist(out), (0, ""))
        return (out / "development.html").read_text(encoding="utf-8")

    def test_tc103_card_shows_the_first_next_and_zero_shows_a_dash(self):
        page = self._page(two_project_data())
        self.assertEqual(page.count("次の予定: 先頭の予定（架空）"), 1)
        self.assertNotIn("次の予定: 2 番目の予定（架空）", page)
        self.assertEqual(page.count("次の予定: —"), 1)
        # 一覧には 2 件とも出る
        self.assertIn("先頭の予定（架空）</li>", page)
        self.assertIn("2 番目の予定（架空）</li>", page)

    def test_tc103_no_next_at_all_shows_the_empty_sentence(self):
        data = two_project_data()
        data["next"] = []
        page = self._page(data)
        self.assertIn(EMPTY, page)
        self.assertEqual(page.count("次の予定: —"), 2)

    def test_tc103_past_when_passes(self):
        data = two_project_data()
        data["next"][0]["when"] = "2000-01 上旬"
        page = self._page(data)
        self.assertIn("2000-01 上旬", page)

    def test_tc103_doc_section_is_checked(self):
        self.assertEqual(run_check(DOC), (0, "", ""))
        text = DOC.read_text(encoding="utf-8")
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        p = Path(tmp.name) / "bonus-update.md"
        p.write_text(text.replace(HEADING + "\n", ""), encoding="utf-8")
        code, out, err = run_check(p)
        self.assertEqual(code, 1)
        self.assertIn(f": {HEADING}: 節がない", err)
        start = text.index(HEADING + "\n")
        end = text.index("\n## ", start + 1)
        body = text[start:end]
        for w in WORDS:
            with self.subTest(word=w):
                self.assertIn(w, body)
                p.write_text(text[:start] + body.replace(w, "") + text[end:], encoding="utf-8")
                code, out, err = run_check(p)
                self.assertEqual(code, 1)
                self.assertIn(f"{w} がない", err)


if __name__ == "__main__":
    unittest.main()
