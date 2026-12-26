"""OQ の書き方の点検（TC-096）。本物の文書を一時の場所に写して壊す。"""
import tempfile
import unittest
from pathlib import Path

from tests.check_process_docs import OQS, check_open_questions
from tests.support import ROOT

TITLE = "架空の題"
ANSWER_LINES = ("- 止める M: M2", "- 暫定: 架空の暫定", "- 影響の範囲: 架空の範囲")
CARRY_LINES = ("- 暫定: 架空の暫定", "- gaps: G-999")


class Tc096OpenQuestionsForm(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.text = (ROOT / OQS).read_text(encoding="utf-8")

    def _check(self, text):
        dst = self.tmp / OQS
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(text, encoding="utf-8")
        return check_open_questions(self.tmp)

    def _fake(self, listed, body_state, lines, with_body=True):
        text = self.text.rstrip("\n") + f"\n| OQ-999 | {TITLE} | リスク | {listed} | 暫定 | 影響 |\n"
        if with_body:
            body = [f"### OQ-999 — {TITLE}", "", f"- 状態: {body_state}", *lines, ""]
            text += "\n" + "\n".join(body)
        return text

    def _assert_clean_output(self, problems):
        self.assertNotIn(TITLE, "\n".join(problems))

    def test_tc096_real_open_questions_pass(self):
        self.assertEqual(self._check(self.text), [])

    def test_tc096_answer_needed_with_three_lines_passes(self):
        self.assertEqual(self._check(self._fake("要回答", "要回答", ANSWER_LINES)), [])

    def test_tc096_answer_needed_missing_a_line_fails(self):
        for i, head in enumerate(("- 止める M:", "- 暫定:", "- 影響の範囲:")):
            with self.subTest(missing=head):
                lines = [ln for j, ln in enumerate(ANSWER_LINES) if j != i]
                problems = self._check(self._fake("要回答", "要回答", lines))
                self.assertEqual(problems, [f"{OQS}: OQ-999: {head} の行がない"])
                self._assert_clean_output(problems)

    def test_tc096_carried_over_with_two_lines_passes(self):
        self.assertEqual(self._check(self._fake("持ち越し", "持ち越し", CARRY_LINES)), [])

    def test_tc096_carried_over_missing_a_line_or_no_gap_id_fails(self):
        cases = {
            "- 暫定:": [CARRY_LINES[1]],
            "- gaps:": [CARRY_LINES[0]],
        }
        for head, lines in cases.items():
            with self.subTest(missing=head):
                problems = self._check(self._fake("持ち越し", "持ち越し", lines))
                self.assertEqual(problems, [f"{OQS}: OQ-999: {head} の行がない"])
                self._assert_clean_output(problems)
        with self.subTest(missing="gaps id"):
            problems = self._check(self._fake("持ち越し", "持ち越し", [CARRY_LINES[0], "- gaps: なし"]))
            self.assertEqual(problems, [f"{OQS}: OQ-999: - gaps: の行がない"])

    def test_tc096_state_differing_between_list_and_body_fails(self):
        problems = self._check(self._fake("決定", "要回答", ANSWER_LINES))
        self.assertEqual(problems, [f"{OQS}: OQ-999: 状態が一覧と本文で違う"])
        self._assert_clean_output(problems)

    def test_tc096_real_oq_without_state_line_fails(self):
        head, sep, tail = self.text.partition("### OQ-001 — ")
        self.assertTrue(sep)
        self.assertIn("- 状態: 決定\n", tail)
        problems = self._check(head + sep + tail.replace("- 状態: 決定\n", "", 1))
        self.assertEqual(problems, [f"{OQS}: OQ-001: - 状態: の行がちょうど 1 つでない"])

    def test_tc096_missing_body_fails(self):
        problems = self._check(self._fake("決定", "決定", [], with_body=False))
        self.assertEqual(problems, [f"{OQS}: OQ-999: 本文がない"])
        self._assert_clean_output(problems)

    def test_tc096_unknown_state_value_fails(self):
        problems = self._check(self._fake("保留", "保留", []))
        self.assertEqual(problems, [f"{OQS}: OQ-999: 状態の値が決まりにない"])
        self._assert_clean_output(problems)


if __name__ == "__main__":
    unittest.main()
