"""構想の受け入れ条件の追跡の点検（TC-098）。本物の文書を一時の場所に写して壊す。"""
import tempfile
import unittest
from pathlib import Path

from tests.check_process_docs import (BRIEF, BRIEF_MAP, REQUIREMENTS, TEST_PLAN,
                                      check_brief_trace)
from tests.support import ROOT

FILES = (BRIEF, BRIEF_MAP, REQUIREMENTS, TEST_PLAN)
ROW_MOCK = "| デザイン | 実装前にモックまたはArtifactが提示されている |"
ROW_TOP = "| デザイン | トップページと主要セクションのデザインを確認できる |"
ROW_VIEW = "| デザイン | PC・スマートフォンの表示方針が合意されている |"
ROW_OVERVIEW = "| コンテンツ | BONUSの概要・設計思想が説明されている |"
ITEM_WORDS = ("実装前にモック", "トップページと主要", "表示方針", "設計思想")


class Tc098BriefAcceptanceTrace(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.texts = {rel: (ROOT / rel).read_text(encoding="utf-8") for rel in FILES}
        self.plan_lines = self.texts[TEST_PLAN].splitlines()

    def _check(self, plan_lines=None, **overrides):
        texts = dict(self.texts)
        if plan_lines is not None:
            texts[TEST_PLAN] = "\n".join(plan_lines) + "\n"
        texts.update(overrides)
        for rel, text in texts.items():
            dst = self.tmp / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(text, encoding="utf-8")
        return check_brief_trace(self.tmp)

    def _row_index(self, prefix):
        hits = [i for i, ln in enumerate(self.plan_lines) if ln.startswith(prefix)]
        self.assertEqual(len(hits), 1)
        return hits[0]

    def _edited(self, prefix, old, new):
        lines = list(self.plan_lines)
        i = self._row_index(prefix)
        self.assertIn(old, lines[i])
        lines[i] = lines[i].replace(old, new, 1)
        return lines

    def _assert_no_item_text(self, problems):
        out = "\n".join(problems)
        for word in ITEM_WORDS:
            self.assertNotIn(word, out)

    def test_tc098_real_trace_passes(self):
        self.assertEqual(self._check(), [])

    def test_tc098_removing_a_row_fails(self):
        lines = list(self.plan_lines)
        del lines[self._row_index(ROW_TOP)]
        problems = self._check(lines)
        self.assertIn(f"{TEST_PLAN}: 構想の受け入れ条件の追跡: 項目の数が違う", problems)
        self._assert_no_item_text(problems)

    def test_tc098_swapping_rows_fails(self):
        lines = list(self.plan_lines)
        a, b = self._row_index(ROW_MOCK), self._row_index(ROW_TOP)
        lines[a], lines[b] = lines[b], lines[a]
        problems = self._check(lines)
        self.assertEqual(len(problems), 2)
        self.assertIn(f"{TEST_PLAN}: {a_pos(lines, ROW_TOP)} 番目の項目が 10. と違う", problems)
        self._assert_no_item_text(problems)

    def test_tc098_duplicating_a_row_fails(self):
        lines = list(self.plan_lines)
        i = self._row_index(ROW_MOCK)
        lines.insert(i, lines[i])
        problems = self._check(lines)
        self.assertIn(f"{TEST_PLAN}: 構想の受け入れ条件の追跡: 項目の数が違う", problems)
        self._assert_no_item_text(problems)

    def test_tc098_nonexistent_numbers_fail(self):
        cases = (
            (ROW_TOP, "| FR-001 |", "| FR-999 |", "FR-999"),
            (ROW_VIEW, "| NFR-008 |", "| NFR-099 |", "NFR-099"),
            (ROW_TOP, "| TC-001 |", "| TC-999 |", "TC-999"),
        )
        for prefix, old, new, rid in cases:
            with self.subTest(id=rid):
                problems = self._check(self._edited(prefix, old, new))
                self.assertEqual(problems, [f"{TEST_PLAN}: {rid}: 存在しない"])
                self._assert_no_item_text(problems)

    def test_tc098_row_without_tc_and_master_fails(self):
        problems = self._check(self._edited(ROW_OVERVIEW, "| TC-020 |", "| なし |"))
        self.assertEqual(len(problems), 1)
        self.assertTrue(problems[0].endswith("TC もマスターの列もない"))
        self._assert_no_item_text(problems)

    def test_tc098_master_cell_in_a_wrong_form_fails(self):
        lines = list(self.plan_lines)
        i = self._row_index(ROW_OVERVIEW)
        head, _, _ = lines[i].rpartition("| なし |")
        lines[i] = head + "| 架空の値 |"
        problems = self._check(lines)
        self.assertEqual(len(problems), 1)
        self.assertTrue(problems[0].endswith("マスターの列の形"))
        self.assertNotIn("架空の値", problems[0])

    def test_tc098_brief_map_row_must_point_to_the_trace(self):
        text = self.texts[BRIEF_MAP]
        self.assertIn("構想の受け入れ条件の追跡", text)
        problems = self._check(**{BRIEF_MAP: text.replace("構想の受け入れ条件の追跡", "")})
        self.assertEqual(problems, [f"{BRIEF_MAP}: 10.: 追跡の表を指していない"])


def a_pos(lines, prefix):
    """追跡の表の中で、行が何番目の項目かを数える。"""
    rows = [ln for ln in lines if ln.startswith("| ") and ln.count("|") == 7
            and not ln.startswith("| 観点 ") and not ln.startswith("|---")
            and any(ln.startswith(p) for p in ("| デザイン |", "| コンテンツ |", "| 自動更新 |", "| セキュリティ・運用 |"))]
    return next(n for n, ln in enumerate(rows, start=1) if ln.startswith(prefix))


if __name__ == "__main__":
    unittest.main()
