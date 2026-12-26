"""M2 の完了の判断の枠の点検（TC-097）。本物の文書を一時の場所に写して壊す。"""
import tempfile
import unittest
from pathlib import Path

from tests.check_process_docs import GAPS, ROADMAP, check_m2_frame
from tests.support import ROOT

FAKE_ITEM = "架空の項目の文"


class Tc097M2DoneFrame(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.gaps = (ROOT / GAPS).read_text(encoding="utf-8")
        self.roadmap = (ROOT / ROADMAP).read_text(encoding="utf-8")

    def _check(self, gaps=None, roadmap=None):
        for rel, text in ((GAPS, self.gaps if gaps is None else gaps),
                          (ROADMAP, self.roadmap if roadmap is None else roadmap)):
            dst = self.tmp / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(text, encoding="utf-8")
        return check_m2_frame(self.tmp)

    def _replace(self, old, new):
        self.assertIn(old, self.roadmap)
        return self.roadmap.replace(old, new, 1)

    def _drop_lines(self, prefix, text=None):
        text = self.roadmap if text is None else text
        lines = text.splitlines()
        kept = [ln for ln in lines if not ln.startswith(prefix)]
        self.assertLess(len(kept), len(lines))
        return "\n".join(kept) + "\n"

    def test_tc097_real_docs_pass(self):
        self.assertEqual(self._check(), [])

    def test_tc097_dropping_an_id_from_the_listed_rows_fails(self):
        problems = self._check(roadmap=self._replace("G-033・G-034", "G-034"))
        self.assertEqual(problems, [f"{ROADMAP}: G-033: 範囲にない"])

    def test_tc097_extra_m2_row_in_gaps_fails_in_reverse_direction(self):
        gaps = self.gaps.rstrip("\n") + f"\n| G-999 | 後回し | M2 | {FAKE_ITEM} | 暫定 |\n"
        problems = self._check(gaps=gaps)
        self.assertEqual(problems, [f"{ROADMAP}: G-999: 範囲にない"])
        self.assertNotIn(FAKE_ITEM, "\n".join(problems))

    def test_tc097_range_id_not_in_gaps_fails(self):
        roadmap = self._replace("### 範囲\n\n", f"### 範囲\n\n- G-998: {FAKE_ITEM}\n")
        problems = self._check(roadmap=roadmap)
        self.assertEqual(problems, [f"{ROADMAP}: G-998: gaps にない"])
        self.assertNotIn(FAKE_ITEM, "\n".join(problems))

    def test_tc097_range_id_of_an_m1_row_fails(self):
        roadmap = self._replace("### 範囲\n\n", f"### 範囲\n\n- G-002: {FAKE_ITEM}\n")
        self.assertEqual(self._check(roadmap=roadmap), [f"{ROADMAP}: G-002: 向かう M が M2 でない"])

    def test_tc097_range_id_listed_twice_fails(self):
        roadmap = self._replace("### 範囲\n\n", f"### 範囲\n\n- G-008: {FAKE_ITEM}\n")
        self.assertEqual(self._check(roadmap=roadmap), [f"{ROADMAP}: G-008: 範囲に 2 回ある"])

    def test_tc097_reference_inside_an_item_sentence_is_not_counted(self):
        roadmap = self._replace("- G-061: ", "- G-061: G-002 を文の中で参照する。")
        self.assertEqual(self._check(roadmap=roadmap), [])

    def test_tc097_dropping_the_minor_fixes_item_fails_for_all_three(self):
        problems = self._check(roadmap=self._drop_lines("- G-018・G-020・G-023:"))
        self.assertEqual(problems, [f"{ROADMAP}: {g}: 範囲にない" for g in ("G-018", "G-020", "G-023")])

    def test_tc097_required_ids_must_stay_in_the_range(self):
        for gid in ("G-001", "G-006", "G-008", "G-022", "G-029"):
            with self.subTest(gid=gid):
                roadmap = self._drop_lines((f"- {gid} ", f"- {gid}:"))
                gap_lines = [
                    ln.replace("| M2 |", "| M3 |", 1) if ln.startswith(f"| {gid} |") else ln
                    for ln in self.gaps.splitlines()
                ]
                problems = self._check(gaps="\n".join(gap_lines) + "\n", roadmap=roadmap)
                self.assertEqual(problems, [f"{ROADMAP}: {gid}: 必ず要る項目が範囲にない"])

    def test_tc097_acceptance_items_are_required(self):
        cases = {
            "- マスターが確かめるもの": "マスターが確かめるもの の項目がない",
            "- ジョブが作るもの": "ジョブが作るもの の項目がない",
            "- 向かう M が M2": "gaps の残りがない旨の項目がない",
        }
        for prefix, expected in cases.items():
            with self.subTest(prefix=prefix):
                problems = self._check(roadmap=self._drop_lines(prefix))
                self.assertEqual(problems, [f"{ROADMAP}: 受け入れ条件: {expected}"])


if __name__ == "__main__":
    unittest.main()
