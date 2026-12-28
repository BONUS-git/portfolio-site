"""準備書の表の形の点検（TC-107）。本物の文書と、壊した写しで確かめる。"""
import re
import unittest

from tests.support import ROOT

DOC = ROOT / ".ai" / "deploy" / "readiness.md"
HEADER = ["項目", "種類", "状態", "根拠・メモ"]
STATES = {"未確認", "秘書が決めた", "マスターの用意が要る", "用意済み"}


def check(text):
    """問題の一覧（文字列）を返す。空なら通る。"""
    errs = []
    if len(re.findall(r"^- 確かめた M: M\d+$", text, re.M)) != 1:
        errs.append("確かめた M の行が 1 つではない")
    rows = [[c.strip() for c in ln.strip().strip("|").split("|")]
            for ln in text.splitlines() if ln.startswith("|")]
    start = next((i for i, r in enumerate(rows) if r == HEADER), None)
    if start is None:
        return errs + ["表の見出しが決まった 4 列ではない"]
    data = []
    for r in rows[start + 2:]:
        if r == ["費用", "月額", "年額（1 年目）", "年額（2 年目から）", "前提"]:
            break
        data.append(r)
    if not data:
        errs.append("データの行がない")
    for r in data:
        if len(r) != 4:
            errs.append(f"{r[0]}: 4 列ではない")
            continue
        name, _, state, basis = r
        if state not in STATES:
            errs.append(f"{name}: 状態が 4 つの値のどれでもない")
        elif state == "マスターの用意が要る" and not re.search(r"PS-\d+|G-\d+", basis):
            errs.append(f"{name}: 根拠にチケットの ID か G-NNN がない")
        elif state == "秘書が決めた" and not re.search(r"ADR \d+|OQ-\d+", basis):
            errs.append(f"{name}: 根拠に ADR か OQ の番号がない")
    return errs


class Tc107ReadinessTable(unittest.TestCase):
    def setUp(self):
        self.text = DOC.read_text(encoding="utf-8")

    def test_tc107_real_doc_passes(self):
        self.assertEqual(check(self.text), [])

    def test_tc107_missing_m_line_fails(self):
        t = re.sub(r"^- 確かめた M: M\d+\n", "", self.text, flags=re.M)
        self.assertNotEqual(check(t), [])

    def test_tc107_unknown_state_fails(self):
        t = self.text.replace("| 秘書が決めた |", "| 決めた |", 1)
        self.assertNotEqual(check(t), [])

    def test_tc107_master_row_without_id_fails(self):
        lines = []
        for ln in self.text.splitlines(keepends=True):
            if "| マスターの用意が要る |" in ln:
                head = ln.split("| マスターの用意が要る |")[0]
                ln = head + "| マスターの用意が要る | 根拠の番号なし |\n"
            lines.append(ln)
        self.assertNotEqual(check("".join(lines)), [])

    def test_tc107_secretary_row_without_adr_fails(self):
        lines = []
        for ln in self.text.splitlines(keepends=True):
            if "| 秘書が決めた |" in ln:
                head = ln.split("| 秘書が決めた |")[0]
                ln = head + "| 秘書が決めた | 番号なし |\n"
            lines.append(ln)
        self.assertNotEqual(check("".join(lines)), [])


if __name__ == "__main__":
    unittest.main()
