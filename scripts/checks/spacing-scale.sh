#!/bin/sh
# TC-090（G-076・FR-054・REQ-146）: assets/style.css の余白の段の点検。
# 使い方: sh scripts/checks/spacing-scale.sh [<css>]（レポジトリの根から。既定は assets/style.css）。ネットワークなし。
# 断る: margin*・padding*・gap・row-gap・column-gap に px で直に書いた 7px 以上の値が段（8・12・16・24・32・48）の外にある
# （calc の中の px・負の値も同じ。var(--sN) と 0〜6px の細かな位置合わせは除く）・:root の --s1〜--s7 が 4・8・12・16・24・32・48px でない。
# 失敗のときは標準エラーに `TC-090: <パス>: <項目>（<行の番号> 行）` だけを出し、CSS の中身は出さない。test-results/ は読まない・書かない。
# [assumed] 4px は段の値だが 7px 未満なので直に書いてよい。7px 以上の許す値は 段から 4 を除いた 8〜48。
set -eu
export LC_ALL=C
export PYTHONDONTWRITEBYTECODE=1

css=${1:-assets/style.css}

[ ! -L "$css" ] || { printf 'TC-090: %s: 記号リンク\n' "$css" >&2; exit 1; }
[ -f "$css" ] || { printf 'TC-090: %s: ファイルがない\n' "$css" >&2; exit 1; }

exec python3 -I - "$css" <<'PY'
import re
import sys

path = sys.argv[1]
try:
    raw = open(path, encoding="utf-8", errors="replace").read()
except OSError:
    print("TC-090: %s: ファイルがない" % path, file=sys.stderr)
    sys.exit(1)

# 注釈は改行を残して空白にする（行の番号を保つ）。文字列の中は触らない
out, i, n, quote = [], 0, len(raw), None
while i < n:
    c = raw[i]
    if quote:
        out.append(c)
        if c == "\\" and i + 1 < n:
            out.append(raw[i + 1]); i += 1
        elif c == quote:
            quote = None
    elif c in "\"'":
        quote = c; out.append(c)
    elif raw.startswith("/*", i):
        j = raw.find("*/", i + 2)
        j = n if j < 0 else j + 2
        out.append("".join("\n" if ch == "\n" else " " for ch in raw[i:j]))
        i = j
        continue
    else:
        out.append(c)
    i += 1
text = "".join(out)

# (前置きの並び, 名前, 値, 行) を取り出す。文字列と括弧の中の {};: は区切りにしない
decls, stack, buf, line, start, started = [], [], [], 1, 1, False
quote, paren = None, 0


def flush_decl(chunk, ln):
    if ":" in chunk:
        name, _, value = chunk.partition(":")
        decls.append((tuple(stack), name.strip().lower(), value.strip(), ln))


for ch in text:
    if not started and not ch.isspace():
        started, start = True, line
    if quote:
        buf.append(ch)
        if ch == quote:
            quote = None
    elif ch in "\"'":
        quote = ch; buf.append(ch)
    elif ch == "(":
        paren += 1; buf.append(ch)
    elif ch == ")":
        paren = max(0, paren - 1); buf.append(ch)
    elif ch == "{" and paren == 0:
        stack.append(" ".join("".join(buf).split()))
        buf, started = [], False
    elif ch == "}" and paren == 0:
        flush_decl("".join(buf), start)
        buf, started = [], False
        if stack:
            stack.pop()
    elif ch == ";" and paren == 0:
        flush_decl("".join(buf), start)
        buf, started = [], False
    else:
        buf.append(ch)
    if ch == "\n":
        line += 1

found = []
SPACING = re.compile(r"(?:margin|padding)(?:-[a-z]+)*|gap|row-gap|column-gap")
PX = re.compile(r"(-?\d*\.?\d+)\s*px", re.I)
ALLOWED = {8, 12, 16, 24, 32, 48}
SCALE = {"--s1": 4, "--s2": 8, "--s3": 12, "--s4": 16, "--s5": 24, "--s6": 32, "--s7": 48}
defined = {}
for pre, name, value, ln in decls:
    v = value.lower()
    if name in SCALE and pre == (":root",):
        defined[name] = (v, ln)
    if name.startswith("--") or not SPACING.fullmatch(name):
        continue
    for m in PX.finditer(v):
        size = abs(float(m.group(1)))
        if size >= 7 and size not in ALLOWED:
            found.append((ln, "段の外の余白"))
for name, px in SCALE.items():
    got = defined.get(name)
    if got is None:
        found.append((1, "段の定義がない"))
    elif got[0] != "%dpx" % px:
        found.append((got[1], "段の定義が違う"))

if found:
    for ln, item in sorted(set(found)):
        print("TC-090: %s: %s（%d 行）" % (path, item, ln), file=sys.stderr)
    sys.exit(1)
PY
