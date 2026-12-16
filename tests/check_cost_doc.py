"""費用の見込みの点検（TC-044・TC-045。標準ライブラリだけ）。

使い方: python3 -m tests.check_cost_doc <文書のパス>
終了の値: 通れば 0、見つけたら 1、文書が読めない・引数の誤りは 2。
出力は 1 件 1 行（標準エラー）で、見つけた値と行の番号は出さない。

- TC-044: 「費用の見込み」「費用の前提」の見出しがそれぞれちょうど 1 つ。3 つの費用の行に月額（`0 円` の形）と前提がある
- TC-045: 前提の節に案 A の語がある。BONUS 側の費用を入れない旨の行がある。ドメインの月額が 0 円。
  文書全体に実在の名前の形（C1・C4・URL・ドメイン名・長い数字の列）がない
"""
import re
import sys
from pathlib import Path

from tests.check_bonus_doc import _C4, _sections
from tools.verify.rules import find_credentials

COST = "## 費用の見込み"
PREMISE = "## 費用の前提"
ROWS = ("ホスティング", "ドメイン", "このレポジトリ側の自動の実行の環境")
PREMISE_WORDS = ("案 A", "独自ドメインなし", "年 0 円")
NO_BONUS_LINE = re.compile(r"^BONUS 側.*費用は入れない", re.M)
AMOUNT = re.compile(r"^[0-9][0-9,]* 円$")
DOMAIN_NAME = re.compile(r"\b[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.(?:com|net|org|jp|io|dev|app|co|info|biz|invalid|internal|local)\b")
LONG_DIGITS = re.compile(r"[0-9]{12,}")


def _table_rows(body):
    rows = []
    for line in body.splitlines():
        if line.startswith("|"):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows


def check(path):
    """問題の行の list（空なら通る）。読めなければ OSError。"""
    text = Path(path).read_text(encoding="utf-8")
    problems = []
    sections = _sections(text)
    bodies = {}
    for heading in (COST, PREMISE):
        found = sections.get(heading, [])
        if len(found) != 1:
            problems.append(f"{path}: {heading}: 節がない")
        else:
            bodies[heading] = found[0]
    if COST in bodies:
        rows = _table_rows(bodies[COST])
        for name in ROWS:
            row = next((r for r in rows if r and r[0].startswith(name)), None)
            if row is None or len(row) < 5:
                problems.append(f"{path}: {COST}: {name} の行がない")
                continue
            if not AMOUNT.match(row[1]):
                problems.append(f"{path}: {COST}: {name} の月額の形")
            if not row[4]:
                problems.append(f"{path}: {COST}: {name} の前提がない")
            if name == "ドメイン" and row[1] != "0 円":
                problems.append(f"{path}: {COST}: ドメインの月額が 0 円でない")
        if not NO_BONUS_LINE.search(bodies[COST]):
            problems.append(f"{path}: {COST}: BONUS 側の費用を入れない旨の行がない")
    if PREMISE in bodies:
        if not re.search(r"^- ", bodies[PREMISE], re.M):
            problems.append(f"{path}: {PREMISE}: 箇条がない")
        for word in PREMISE_WORDS:
            if word not in bodies[PREMISE]:
                problems.append(f"{path}: {PREMISE}: {word} がない")
    if find_credentials(text):
        problems.append(f"{path}: C1")
    if any(find(text) for find in _C4):
        problems.append(f"{path}: C4")
    if "://" in text:
        problems.append(f"{path}: URL")
    if DOMAIN_NAME.search(text):
        problems.append(f"{path}: ドメイン名")
    if LONG_DIGITS.search(text):
        problems.append(f"{path}: 長い数字の列")
    return problems


def main(argv):
    if len(argv) != 1:
        print("使い方: python3 -m tests.check_cost_doc <文書のパス>", file=sys.stderr)
        return 2
    try:
        problems = check(argv[0])
    except (OSError, UnicodeDecodeError):
        print("費用の見込みの点検: 文書が読めない", file=sys.stderr)
        return 2
    for p in problems:
        print(p, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
