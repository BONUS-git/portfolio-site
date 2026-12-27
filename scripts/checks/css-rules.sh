#!/bin/sh
# TC-087（G-076・FR-053・REQ-141・REQ-147・REQ-148）: assets/style.css の見た目の規則の点検。
# 使い方: sh scripts/checks/css-rules.sh [<css>]（レポジトリの根から。既定は assets/style.css）。ネットワークなし。
# 断る: 影（box-shadow・text-shadow・drop-shadow(）・グラデーションの文字（background-clip: text）・4px を超える角丸（px の値。
# 50% の円は対象外）・カスタムプロパティの外の色（mask-image の #000 は透明度の指定なので除く）・
# 稼働中の点（.pulse）のほかの animation・reduced-motion で .pulse の animation を止める指定がないこと。
# 失敗のときは標準エラーに `TC-087: <パス>: <項目>（<行の番号> 行）` だけを出し、CSS の中身は出さない。
# [assumed] drop-shadow( も影として断る。名前に radius を含むカスタムプロパティも角丸として見る。
set -eu
export LC_ALL=C
export PYTHONDONTWRITEBYTECODE=1

css=${1:-assets/style.css}

[ ! -L "$css" ] || { printf 'TC-087: %s: 記号リンク\n' "$css" >&2; exit 1; }
[ -f "$css" ] || { printf 'TC-087: %s: ファイルがない\n' "$css" >&2; exit 1; }

exec python3 -I - "$css" <<'PY'
import re
import sys

path = sys.argv[1]
try:
    raw = open(path, encoding="utf-8", errors="replace").read()
except OSError:
    print("TC-087: %s: ファイルがない" % path, file=sys.stderr)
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


def hit(item, ln):
    found.append((ln, item))


MASK = re.compile(r"^(?:-webkit-)?mask-image$")
COLOR = re.compile(r"#[0-9a-f]{3,8}\b|rgba?\(|hsla?\(", re.I)
PX = re.compile(r"(-?\d*\.?\d+)\s*px", re.I)
reduced = False
pulse_stopped = False
for pre, name, value, ln in decls:
    v = value.lower()
    if name in ("box-shadow", "text-shadow") and v != "none":
        hit("影", ln)
    if "drop-shadow(" in v:
        hit("影", ln)
    if name in ("background-clip", "-webkit-background-clip") and re.search(r"\btext\b", v):
        hit("グラデーションの文字", ln)
    if re.fullmatch(r"border(-[a-z]+)*-radius", name) or ("radius" in name and name.startswith("--")):
        if any(float(m.group(1)) > 4 for m in PX.finditer(v)):
            hit("4px を超える角丸", ln)
    if not name.startswith("--"):
        check = v
        if MASK.match(name):
            check = re.sub(r"#0{3}(?:0{3})?\b", "", check)
        if COLOR.search(check):
            hit("カスタムプロパティの外の色", ln)
    if re.fullmatch(r"(?:-webkit-)?animation(?:-name)?", name) and v != "none":
        if not pre or pre[-1] != ".pulse":
            hit("稼働中の点のほかの animation", ln)
    if name in ("animation", "-webkit-animation") and v == "none" and pre and pre[-1] == ".pulse" \
            and any(re.search(r"prefers-reduced-motion\s*:\s*reduce", p) for p in pre[:-1]):
        pulse_stopped = True
if not pulse_stopped:
    hit("動きを止める指定がない", 1)

if found:
    for ln, item in sorted(set(found)):
        print("TC-087: %s: %s（%d 行）" % (path, item, ln), file=sys.stderr)
    sys.exit(1)
PY
