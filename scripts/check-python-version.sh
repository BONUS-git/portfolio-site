#!/bin/sh
# 版の点検（S-19・ADR 0013）。Python のコードを動かす前に、`python3` の版（主.副）を `.python-version` と比べる。
# 使い方: check-python-version.sh [版のファイル] [python のコマンド]（省略時は .python-version と python3）
# ファイルがない・形が違う・版が違うときは「版の点検: …」を出して 1 で終わる。
set -u
cd "$(dirname "$0")/.."
vfile=${1:-.python-version}
py=${2:-python3}

fail() { echo "版の点検: $1" >&2; exit 1; }

[ -f "$vfile" ] || fail "$vfile がない"
lines=$(wc -l < "$vfile" | tr -d ' ')
want=$(head -n 1 "$vfile" | tr -d '\r')
[ "$lines" -eq 1 ] || fail "$vfile が 1 行でない"
case $want in
    [0-9]*.[0-9]*) : ;;
    *) fail "$vfile の形が <主>.<副> でない" ;;
esac
out=$("$py" --version 2>&1) || fail "$py の版が読めない"
got=$(printf '%s\n' "$out" | sed -n 's/^Python \([0-9][0-9]*\.[0-9][0-9]*\).*/\1/p')
[ -n "$got" ] || fail "$py の版が読めない"
[ "$got" = "$want" ] || fail "$py の版 $got が $vfile の $want と違う"
exit 0
