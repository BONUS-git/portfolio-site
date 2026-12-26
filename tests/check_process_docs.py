"""進め方の要件の文書の点検（TC-095〜TC-098。標準ライブラリだけ）。

使い方: python3 -m tests.check_process_docs [--repo DIR]
終了の値: 通れば 0、見つけたら 1、文書が読めない・引数の誤りは 2。
出力は 1 件 1 行（標準エラー）で `<相対パス>: <ID か項目>: <項目>` の形。行やセルの中身は出さない。

- TC-095: gaps の向かう M が M2 の行が、理由か出どころの列に整理の印を持つ
- TC-096: open-questions の一覧の状態と本文の `- 状態:` が同じで、状態ごとの行がある
- TC-097: roadmap 3. の範囲と gaps の M2 の行が両方向で一致し、受け入れ条件の項目がある
- TC-098: ブリーフ 10. の 20 項目の追跡の表が、順・番号・マスターの列とも決まりに合う
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

from tests.check_bonus_doc import _sections

GAPS = ".ai/gaps.md"
OQS = ".ai/open-questions.md"
ROADMAP = ".ai/roadmap.md"
BRIEF = ".ai/brief.md"
BRIEF_MAP = ".ai/brief-map.md"
TEST_PLAN = ".ai/tests/test-plan.md"
REQUIREMENTS = ".ai/requirements.md"

MARK = re.compile(
    r"決定|暫定|残りはない|\[外待ち\]|OQ-\d{3}|ADR \d{4}|FR-\d{3}|TC-\d{3}|PS-\d{3}"
)
GAP_ROW = re.compile(r"^\|\s*(G-\d{3})\s*\|")
OQ_ROW = re.compile(r"^\|\s*(OQ-\d{3})\s*\|")
OQ_HEAD = re.compile(r"^### (OQ-\d{3}) — ")
OQ_STATES = ("要回答", "決定", "持ち越し")
GAP_ID = re.compile(r"G-\d{3}")
ITEM_HEAD = re.compile(r"^- (G-\d{3}(?:・G-\d{3})*)")
ABOVE_ITEM = "- 上に書かない向かう M が M2 の行"
REQUIRED_IN_FRAME = ("G-001", "G-006", "G-008", "G-022", "G-029")
TRACE_HEADING = "## 構想の受け入れ条件の追跡"
BRIEF_HEADING = "## 10. 受け入れ条件"
ID_SPAN = re.compile(r"((?:NFR|FR|TC)-\d{3})(?:〜((?:NFR|FR|TC)-\d{3}))?")
MASTER_CELL = re.compile(r"^(?:G-\d{3}|PS-\d{3}|M1-\d+)(?:・(?:G-\d{3}|PS-\d{3}|M1-\d+))*$")


def _read(root, rel):
    return (Path(root) / rel).read_text(encoding="utf-8")


def _cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _gap_rows(text):
    """[(G-NNN, セルの list)]。"""
    rows = []
    for line in text.splitlines():
        m = GAP_ROW.match(line)
        if m:
            rows.append((m.group(1), _cells(line)))
    return rows


def _subsections(body):
    """### 見出しごとの本文 {見出しの行: 本文}。"""
    found, current = {}, None
    for line in body.splitlines():
        if line.startswith("### "):
            current = line.rstrip()
            found.setdefault(current, [])
            continue
        if current is not None:
            found[current].append(line)
    return {k: "\n".join(v) for k, v in found.items()}


def _items(body):
    """行頭 `- ` の項目ごとの本文（続きの行を含む）の list。"""
    items = []
    for line in body.splitlines():
        if line.startswith("- "):
            items.append([line])
        elif items and line.strip():
            items[-1].append(line)
    return ["\n".join(i) for i in items]


# ---- TC-095 -------------------------------------------------------------

def check_gaps_triage(root):
    text = _read(root, GAPS)
    problems = []
    for gid, cells in _gap_rows(text):
        if len(cells) != 5:
            problems.append(f"{GAPS}: {gid}: 列の数が 5 でない")
            continue
        if cells[2] != "M2":
            continue
        if not MARK.search(cells[3] + "\n" + cells[4]):
            problems.append(f"{GAPS}: {gid}: 整理の印がない")
    return problems


# ---- TC-096 -------------------------------------------------------------

def _oq_bodies(text):
    bodies, current = {}, None
    for line in text.splitlines():
        m = OQ_HEAD.match(line)
        if m:
            current = m.group(1)
            bodies[current] = []
            continue
        if line.startswith("## ") or line.startswith("### "):
            current = None
            continue
        if current is not None:
            bodies[current].append(line)
    return bodies


def check_open_questions(root):
    text = _read(root, OQS)
    problems = []
    listed = {}
    for line in text.splitlines():
        m = OQ_ROW.match(line)
        if m:
            cells = _cells(line)
            listed[m.group(1)] = cells[3] if len(cells) > 3 else ""
    bodies = _oq_bodies(text)
    for oid in sorted(set(listed) | set(bodies)):
        if oid not in bodies:
            problems.append(f"{OQS}: {oid}: 本文がない")
            continue
        if oid not in listed:
            problems.append(f"{OQS}: {oid}: 一覧にない")
            continue
        lines = bodies[oid]
        states = [ln[len("- 状態:"):].strip() for ln in lines if ln.startswith("- 状態:")]
        if len(states) != 1:
            problems.append(f"{OQS}: {oid}: - 状態: の行がちょうど 1 つでない")
            continue
        state = states[0]
        if state not in OQ_STATES:
            problems.append(f"{OQS}: {oid}: 状態の値が決まりにない")
            continue
        if listed[oid] != state:
            problems.append(f"{OQS}: {oid}: 状態が一覧と本文で違う")
        if state == "要回答":
            if not any(re.match(r"^- 止める M: M\d+", ln) for ln in lines):
                problems.append(f"{OQS}: {oid}: - 止める M: の行がない")
            for head in ("- 暫定:", "- 影響の範囲:"):
                if not any(ln.startswith(head) for ln in lines):
                    problems.append(f"{OQS}: {oid}: {head} の行がない")
        elif state == "持ち越し":
            if not any(ln.startswith("- 暫定:") for ln in lines):
                problems.append(f"{OQS}: {oid}: - 暫定: の行がない")
            if not any(ln.startswith("- gaps:") and GAP_ID.search(ln) for ln in lines):
                problems.append(f"{OQS}: {oid}: - gaps: の行がない")
    return problems


# ---- TC-097 -------------------------------------------------------------

def check_m2_frame(root):
    gaps = {}
    for gid, cells in _gap_rows(_read(root, GAPS)):
        gaps[gid] = cells[2] if len(cells) > 2 else ""
    m2_rows = {g for g, m in gaps.items() if m == "M2"}
    problems = []
    bodies = _sections(_read(root, ROADMAP)).get("## 3. M2", [])
    if len(bodies) != 1:
        return [f"{ROADMAP}: 3. M2: 節がない"]
    subs = _subsections(bodies[0])
    scope = subs.get("### 範囲")
    accept = subs.get("### 受け入れ条件")
    if scope is None:
        problems.append(f"{ROADMAP}: 3. M2: 範囲の節がない")
        scope = ""
    if accept is None:
        problems.append(f"{ROADMAP}: 3. M2: 受け入れ条件の節がない")
        accept = ""
    counted = Counter()
    for item in _items(scope):
        if item.startswith(ABOVE_ITEM):
            counted.update(GAP_ID.findall(item))
            continue
        m = ITEM_HEAD.match(item)
        if m:
            counted.update(GAP_ID.findall(m.group(1)))
    for gid, n in sorted(counted.items()):
        if gid not in gaps:
            problems.append(f"{ROADMAP}: {gid}: gaps にない")
        elif gaps[gid] != "M2":
            problems.append(f"{ROADMAP}: {gid}: 向かう M が M2 でない")
        if n > 1:
            problems.append(f"{ROADMAP}: {gid}: 範囲に 2 回ある")
    for gid in sorted(m2_rows - set(counted)):
        problems.append(f"{ROADMAP}: {gid}: 範囲にない")
    for gid in REQUIRED_IN_FRAME:
        if gid not in counted:
            problems.append(f"{ROADMAP}: {gid}: 必ず要る項目が範囲にない")
    items = _items(accept)
    for head in ("- マスターが確かめるもの", "- ジョブが作るもの"):
        if not any(i.startswith(head) for i in items):
            problems.append(f"{ROADMAP}: 受け入れ条件: {head[2:]} の項目がない")
    if not any("向かう M が M2" in i and "残りがない" in i for i in items):
        problems.append(f"{ROADMAP}: 受け入れ条件: gaps の残りがない旨の項目がない")
    return problems


# ---- TC-098 -------------------------------------------------------------

def _brief_items(text):
    bodies = _sections(text).get(BRIEF_HEADING, [])
    items = []
    if len(bodies) != 1:
        return items
    view = None
    for line in bodies[0].splitlines():
        if line.startswith("### "):
            view = line[4:].strip()
            continue
        m = re.match(r"^-\s+\[ \]\s*(.*\S)\s*$", line)
        if m and view is not None:
            items.append((view, m.group(1)))
    return items


def _trace_rows(text):
    bodies = _sections(text).get(TRACE_HEADING, [])
    if len(bodies) != 1:
        return None
    rows = []
    for line in bodies[0].splitlines():
        if not line.startswith("|"):
            continue
        cells = _cells(line)
        if cells and cells[0] == "観点":
            continue
        if cells and set(cells[0]) <= set("-: "):
            continue
        rows.append(cells)
    return rows


def _expand(cell):
    """セルの ID（`〜` の範囲は両端）の list。"""
    ids = []
    for m in ID_SPAN.finditer(cell):
        ids.append(m.group(1))
        if m.group(2):
            ids.append(m.group(2))
    return ids


def check_brief_trace(root):
    problems = []
    brief = _brief_items(_read(root, BRIEF))
    rows = _trace_rows(_read(root, TEST_PLAN))
    if rows is None:
        return [f"{TEST_PLAN}: 構想の受け入れ条件の追跡: 節がない"]
    if len(rows) != len(brief):
        problems.append(f"{TEST_PLAN}: 構想の受け入れ条件の追跡: 項目の数が違う")
    for n, (row, item) in enumerate(zip(rows, brief), start=1):
        if len(row) < 2 or (row[0], row[1]) != item:
            problems.append(f"{TEST_PLAN}: {n} 番目の項目が 10. と違う")
    reqs = _read(root, REQUIREMENTS)
    plan = _read(root, TEST_PLAN)
    known = set(re.findall(r"^\|\s*((?:NFR|FR)-\d{3})\s*\|", reqs, re.M))
    known |= set(re.findall(r"^\|\s*(TC-\d{3})\s*\|", plan, re.M))
    for n, row in enumerate(rows, start=1):
        if len(row) != 6:
            problems.append(f"{TEST_PLAN}: {n} 番目の項目: 列の数が 6 でない")
            continue
        for cell in row[2:5]:
            for rid in _expand(cell):
                if rid not in known:
                    problems.append(f"{TEST_PLAN}: {rid}: 存在しない")
        master = row[5]
        if master != "なし" and not MASTER_CELL.match(master):
            problems.append(f"{TEST_PLAN}: {n} 番目の項目: マスターの列の形")
        has_tc = any(i.startswith("TC-") for i in _expand(row[4]))
        if not has_tc and master == "なし":
            problems.append(f"{TEST_PLAN}: {n} 番目の項目: TC もマスターの列もない")
    mapped = [ln for ln in _read(root, BRIEF_MAP).splitlines() if ln.startswith("| 10. ")]
    if not any("tests/test-plan.md" in ln and "構想の受け入れ条件の追跡" in ln for ln in mapped):
        problems.append(f"{BRIEF_MAP}: 10.: 追跡の表を指していない")
    return problems


CHECKS = (check_gaps_triage, check_open_questions, check_m2_frame, check_brief_trace)


def check_all(root):
    problems = []
    for fn in CHECKS:
        problems.extend(fn(root))
    return problems


def main(argv):
    parser = argparse.ArgumentParser(prog="python3 -m tests.check_process_docs")
    parser.add_argument("--repo", default=".")
    args = parser.parse_args(argv)
    try:
        problems = check_all(Path(args.repo))
    except (OSError, UnicodeDecodeError):
        print("進め方の文書の点検: 文書が読めない", file=sys.stderr)
        return 2
    for p in problems:
        print(p, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
