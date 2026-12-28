"""BONUS 側の手順の文書の点検（TC-038・TC-019・TC-073。標準ライブラリだけ）。

使い方: python3 -m tests.check_bonus_doc <文書のパス>
終了の値: 通れば 0、見つけたら 1、文書が読めない・引数の誤りは 2。
出力は 1 件 1 行（標準エラー）で、見つけた値と行の番号は出さない。

- `SECTIONS` の見出しがそれぞれちょうど 1 つあり、その節の本文に必須の語がすべてある
- 文書全体に C1（認証情報の形）・C4（ホームを含む絶対パス・内部のホスト名・内部のアドレス）の規則と、URL（`://`）の断りをかける。
  規則は写さず、`tools.verify` の関数を呼ぶ
"""
import re
import sys
from pathlib import Path

from tools.verify.rules import find_credentials
from tools.verify.rules_c4_c6 import find_home_paths, find_internal_hosts, find_private_addresses

# (見出し, 節の中に必須の語)。TC-038 は「置き場」「形」「検査の動かし方」「作業の枝と取り込みの依頼」（TC-073 は、その節の送り先の語）、
# TC-072 は「集める範囲（Development）」、TC-019 は「マスターが確かめる項目と範囲」、
# TC-085 は最後の 1 つ
SECTIONS = (
    ("## 置き場", ("content/", "S-15")),
    ("## 形", ("schema/", "content/updates.json", "追記", "passed")),
    ("## 集める範囲（Development）", ("OQ-006", "FR-034", "名前を伏せ", "URL", "G-008")),
    ("## 過ぎた予定（Development）", ("next", "kind: done", "when", "FR-058")),
    ("## Metrics の更新の記録", ("section: metrics", "期間", "取得元", "content/updates.json", "FR-058")),
    ("## 検査の動かし方", ("DENY_LIST_FILE", "python3 -m tools.verify", "sh scripts/check.sh")),
    ("## 作業の枝と取り込みの依頼", ("bonus/update-<YYYYMMDD-HHMM>", "CHECK_PR_BASE", "非公開の受け取りの置き場", "ADR 0014", "OQ-026")),
    ("## 送り直しとやり直し", ("G-036", "同じ更新の記録を 2 件足さない", "終了の値が 1", "終了の値が 2", "S-23")),
    ("## マスターが確かめる項目と範囲", ("C3", "C6", "C7", "OQ-005", "すべての更新")),
    ("## 載せてはいけない値が入ったとき", ("ADR 0016", "個人情報", "拒否の一覧", "履歴を書き換え", "失効", "すべての版", "S-23")),
)

_C4 = (find_home_paths, find_internal_hosts, find_private_addresses)


def _sections(text):
    """{見出しの行: [本文の文字列, ...]}。コードの囲みの中の `## ` は見出しに数えない。"""
    found, current, fence = {}, None, False
    for line in text.splitlines():
        if line.startswith("```"):
            fence = not fence
        if not fence and line.startswith("## "):
            current = line.rstrip()
            found.setdefault(current, []).append([])
            continue
        if current is not None:
            found[current][-1].append(line)
    return {k: ["\n".join(b) for b in v] for k, v in found.items()}


def check(path):
    """問題の行の list（空なら通る）。読めなければ OSError。"""
    text = Path(path).read_text(encoding="utf-8")
    problems = []
    sections = _sections(text)
    for heading, words in SECTIONS:
        bodies = sections.get(heading, [])
        if len(bodies) != 1:
            problems.append(f"{path}: {heading}: 節がない")
            continue
        for word in words:
            if word not in bodies[0]:
                problems.append(f"{path}: {heading}: {word} がない")
    if find_credentials(text):
        problems.append(f"{path}: C1")
    if any(find(text) for find in _C4):
        problems.append(f"{path}: C4")
    if re.search(r"://", text):
        problems.append(f"{path}: URL")
    return problems


def main(argv):
    if len(argv) != 1:
        print("使い方: python3 -m tests.check_bonus_doc <文書のパス>", file=sys.stderr)
        return 2
    try:
        problems = check(argv[0])
    except (OSError, UnicodeDecodeError):
        print("手順の文書の点検: 文書が読めない", file=sys.stderr)
        return 2
    for p in problems:
        print(p, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
