"""レポジトリのファイルの名前の点検 S-27（標準ライブラリだけ）。`.ai/security.md` 6.・`.ai/api.md` 3.2。FR-050・REQ-076。

使い方: python3 -m tools.verify.personal_docs <ファイルの一覧>
一覧は NUL 区切りのパスで、`scripts/checks/no-personal-docs.sh` が `git ls-files -z --cached --others --exclude-standard`
で作って渡す（`tools/` からは git を呼ばない。TC-007）。職務経歴書は個人情報なので、その名前のファイルを
レポジトリに置かない。ファイルの中身は開かない。

名前の規則 `is_resume_name` は 1 つだけ持つ。`--dist` 側の検査（TC-081）は `is_resume_name` を呼ぶ（`dist_personal.py`）。
数えないもの `[assumed]`: チケット・見直しの記録・ADR・TC のテストの、決まった形の名前（`is_excluded`。完全に一致するものだけ）。
チケット・見直し・ADR は題に語を含む文書が今後も増えるので、種類ごとの形に一致するものをすべて数えない（個別のファイルの列挙にしない）。
一覧の名前はバイトで受けて `os.fsdecode` で扱い、出す名前は `layout.clean` を通す。
失敗のときは `S-27: <パス>: 職務経歴書の名前` だけを標準エラーに出す。
終了の値: 0 当たりなし・1 当たりあり・2 引数の誤り・一覧が読めない・一覧が 0 件。
"""
import os
import re
import sys

from tools.verify.layout import clean

_WORDS = ("resume", "cv", "career", "職務経歴")
_EXTS = (".pdf", ".doc", ".docx")
_EXCLUDED = tuple(re.compile(p) for p in (
    r"\.ai/tickets/PS-[0-9]{3}-[a-z0-9-]+\.md",
    r"\.ai/reviews/[0-9]{4}-[a-z0-9-]+\.md",
    r"\.ai/adr/[0-9]{4}-[a-z0-9-]+\.md",
    r"tests/test_tc[0-9]{3}_[a-z0-9_]+\.py",
))


def is_resume_name(rel):
    """職務経歴書の名前か（パスの各要素を小文字にして語を含む、または拡張子が .pdf・.doc・.docx）。"""
    parts = [p.lower() for p in rel.split("/") if p]
    if not parts:
        return False
    if any(w in part for part in parts for w in _WORDS):
        return True
    return parts[-1].endswith(_EXTS)


def is_excluded(rel):
    """数えない形の名前か（完全に一致するものだけ）。"""
    return any(p.fullmatch(rel) for p in _EXCLUDED)


def main(argv):
    if len(argv) != 1:
        print("使い方: python3 -m tools.verify.personal_docs <ファイルの一覧>", file=sys.stderr)
        return 2
    try:
        with open(argv[0], "rb") as f:
            raw = f.read()
    except OSError:
        print("S-27: ファイルの一覧が読めない", file=sys.stderr)
        return 2
    paths = sorted({p for p in raw.split(b"\0") if p})
    if not paths:
        print("S-27: ファイルの一覧が 0 件", file=sys.stderr)
        return 2
    failed = 0
    for raw_rel in paths:
        rel = os.fsdecode(raw_rel)
        if is_excluded(rel) or not is_resume_name(rel):
            continue
        print(f"S-27: {clean(raw_rel.decode('utf-8', errors='replace'))}: 職務経歴書の名前", file=sys.stderr)
        failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
