"""C1〜C7 のテストの一覧の点検（TC-018。標準ライブラリだけ）。

使い方: python3 -m tests.check_test_list --list <一覧の TSV> --junit <JUnit XML>
終了の値: 問題がなければ 0、あれば 1。出力は 1 件 1 行で、テストの中身（失敗の説明）は出さない。

一覧は、タブ区切りの `TC`・`項目`・`形`（失敗 か 通る）・`テスト`（tests.<module>.<Class>.<method>）。
点検すること:
- 行の形と、TC と項目の対応（TC-008→C1 … TC-015→C7・TC-066→C1 か C4・TC-067→C1・TC-068→C2。TC-084 の項目は `-`
  で、C1〜C7 の `失敗`・`通る` の数に入れない）
- メソッド名に `tcNNN` が入っている（TC の番号と同じ）。同じテストの行が重ならない
- TC-008〜TC-015・TC-066〜TC-068・TC-084 のすべてに行がある。C1〜C7 のすべてに `失敗` と `通る` の行がある
- 一覧のテストが JUnit にあり、failure・error・skipped でない
- JUnit にある test_tc008〜test_tc015・test_tc066〜test_tc068・test_tc084 のテストが一覧にある [assumed]
- JUnit に skipped が 1 件もない [assumed]
"""
import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HEADER = ["TC", "項目", "形", "テスト"]
TC_ITEM = {
    "TC-008": ("C1",), "TC-009": ("C2",), "TC-010": ("C3",), "TC-011": ("C3",),
    "TC-012": ("C4",), "TC-013": ("C5",), "TC-014": ("C6",), "TC-015": ("C7",),
    "TC-066": ("C1", "C4"), "TC-067": ("C1",), "TC-068": ("C2",),
    "TC-084": ("-",),  # 項目を持たない（C1〜C7 の数に入れない）
}
ITEMS = ("C1", "C2", "C3", "C4", "C5", "C6", "C7")
FORMS = ("失敗", "通る")
NAME_RE = re.compile(r"^tests\.[A-Za-z0-9_]+\.[A-Za-z0-9_]+\.[A-Za-z0-9_]+$")
COVERED_RE = re.compile(r"^tests\.test_tc(\d{3})_")


def read_list(path):
    """(行の番号, TC, 項目, 形, テスト) の list と、形の問題の行の list を返す。"""
    rows, problems = [], []
    text = Path(path).read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].split("\t") != HEADER:
        problems.append("1: 見出しの行が違う")
    for n, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue
        cols = line.split("\t")
        if len(cols) != 4:
            problems.append(f"{n}: 列が 4 つでない")
            continue
        tc, item, form, test = cols
        if item not in TC_ITEM.get(tc, ()):
            problems.append(f"{n}: TC と項目の対応が違う")
            continue
        if form not in FORMS:
            problems.append(f"{n}: 形が失敗・通るでない")
            continue
        if not NAME_RE.match(test):
            problems.append(f"{n}: テストの名前の形が違う")
            continue
        if f"tc{tc[3:]}" not in test.rsplit(".", 1)[1]:
            problems.append(f"{n}: メソッド名に tc{tc[3:]} が入っていない")
            continue
        rows.append((n, tc, item, form, test))
    return rows, problems


def read_junit(path):
    """{テスト: 状態}（ok・failure・error・skipped）と、skipped の件数を返す。"""
    states, skipped = {}, 0
    for tc in ET.parse(path).getroot().iter("testcase"):
        name = f"{tc.get('classname')}.{tc.get('name')}"
        state = "ok"
        for s in ("failure", "error", "skipped"):
            if tc.find(s) is not None:
                state = s
                break
        if state == "skipped":
            skipped += 1
        # 同じ名前が複数あるときは悪い方を残す
        if states.get(name, "ok") == "ok":
            states[name] = state
    return states, skipped


def check(list_path, junit_path):
    """問題の行の list を返す（空なら通る）。"""
    try:
        rows, problems = read_list(list_path)
    except (OSError, ValueError):
        return ["一覧が読めない"]
    try:
        states, skipped = read_junit(junit_path)
    except (OSError, ET.ParseError):
        return problems + ["JUnit が読めない"]
    seen = {}
    for n, tc, item, form, test in rows:
        if test in seen:
            problems.append(f"{n}: {test}: 行が重なる（{seen[test]} 行と）")
        seen[test] = n
    for tc in TC_ITEM:
        if not any(r[1] == tc for r in rows):
            problems.append(f"{tc}: 一覧に行がない")
    for item in ITEMS:
        for form in FORMS:
            if not any(r[2] == item and r[3] == form for r in rows):
                problems.append(f"{item}: {form}の行がない")
    for n, tc, item, form, test in rows:
        state = states.get(test)
        if state is None:
            problems.append(f"{n}: {test}: JUnit にない")
        elif state != "ok":
            problems.append(f"{n}: {test}: {state}")
    listed = {r[4] for r in rows}
    for name in sorted(states):
        m = COVERED_RE.match(name)
        if m and f"TC-{m.group(1)}" in TC_ITEM and name not in listed:
            problems.append(f"{name}: 一覧にない")
    if skipped:
        problems.append(f"JUnit に skipped が {skipped} 件ある")
    return problems


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", required=True)
    ap.add_argument("--junit", required=True)
    args = ap.parse_args(argv)
    problems = check(args.list, args.junit)
    for p in problems:
        print(f"テストの一覧の点検: {p}", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
