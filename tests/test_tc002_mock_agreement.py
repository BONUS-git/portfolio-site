"""TC-002: notes.md の合意の記述と、compare.md の比べの基準が ac-timeline である。本物を一時の場所に写して壊す。"""
import shutil
import tempfile
import unittest
from pathlib import Path

from tests import check_design
from tests.support import ROOT

NOTES = ".ai/design/notes.md"
COMPARE = ".ai/design/compare.md"
HEAD = "## 6. 合意した見た目の選択"
BASIS = "基準: `.ai/design/mock/ac-timeline/`"


class Tc002MockAgreement(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        (self.repo / ".ai/design/mock/ac-timeline").mkdir(parents=True)
        for rel in (NOTES, COMPARE):
            shutil.copy(ROOT / rel, self.repo / rel)
        self.notes = (self.repo / NOTES).read_text(encoding="utf-8")
        self.compare = (self.repo / COMPARE).read_text(encoding="utf-8")

    def _notes(self, text):
        (self.repo / NOTES).write_text(text, encoding="utf-8")
        return check_design.check_agreement(self.repo)

    def _compare(self, text):
        (self.repo / COMPARE).write_text(text, encoding="utf-8")
        return check_design.check_agreement(self.repo)

    def test_tc002_real_docs_pass(self):
        self.assertEqual(check_design.check_agreement(ROOT), [])

    def test_tc002_without_status_line_fails(self):
        self.assertIn("状態: 確かめ済み", self.notes)
        problems = self._notes(self.notes.replace("状態: 確かめ済み", "状態: 確認中"))
        self.assertEqual(problems, [f"TC-002: {NOTES}: 状態の行がない"])

    def test_tc002_without_agreement_section_fails(self):
        self.assertIn(HEAD + "\n", self.notes)
        problems = self._notes(self.notes.replace(HEAD + "\n", "## 6. 別の節\n"))
        self.assertEqual(problems, [f"TC-002: {NOTES}: 合意の節がちょうど 1 つでない"])

    def test_tc002_two_agreement_sections_fail(self):
        problems = self._notes(self.notes + f"\n{HEAD}\n\n合意。\n")
        self.assertEqual(problems, [f"TC-002: {NOTES}: 合意の節がちょうど 1 つでない"])

    def test_tc002_section_without_the_word_fails(self):
        start = self.notes.index(HEAD)
        end = self.notes.index("\n## 7.")
        body = HEAD + self.notes[start + len(HEAD):end].replace("合意", "了承")
        problems = self._notes(self.notes[:start] + body + self.notes[end:])
        self.assertEqual(problems, [f"TC-002: {NOTES}: 合意の記述がない"])

    def test_tc002_without_basis_line_fails(self):
        self.assertIn(BASIS, self.compare)
        problems = self._compare(self.compare.replace("基準:", "参考:"))
        self.assertEqual(problems, [f"TC-002: {COMPARE}: 基準の行がちょうど 1 つでない"])

    def test_tc002_two_basis_lines_fail(self):
        problems = self._compare(self.compare + f"\n{BASIS}\n")
        self.assertEqual(problems, [f"TC-002: {COMPARE}: 基準の行がちょうど 1 つでない"])

    def test_tc002_basis_pointing_elsewhere_fails(self):
        problems = self._compare(self.compare.replace("mock/ac-timeline/", "mock/other-mock/", 1))
        self.assertEqual(problems, [f"TC-002: {COMPARE}: 基準が ac-timeline を指さない"])

    def test_tc002_basis_without_existing_mock_fails(self):
        (self.repo / ".ai/design/mock/ac-timeline").rmdir()
        self.assertEqual(check_design.check_agreement(self.repo), [f"TC-002: {COMPARE}: 基準のモックが実在しない"])


if __name__ == "__main__":
    unittest.main()
