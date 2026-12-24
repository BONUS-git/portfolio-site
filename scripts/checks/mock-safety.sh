#!/bin/sh
# S-24（G-018・TC-074）: デザインのモック（.ai/design/mock/）の点検。スクリプトと外への読み込みがないことを確かめる。
# 使い方: sh scripts/checks/mock-safety.sh [<dir>]（レポジトリの根から。既定は .ai/design/mock）。ネットワークなし。
# 失敗のときは標準エラーに `S-24: <パス>: <項目>（<行の番号> 行）` だけを出し、当たった値は出さない（CI のログも公開される）。
set -eu
export LC_ALL=C

dir=${1:-.ai/design/mock}
q="'"

fail=0
err() { printf 'S-24: %s\n' "$1" >&2; fail=1; }

[ -d "$dir" ] || { printf 'S-24: %s: ディレクトリがない\n' "$dir" >&2; exit 1; }

links=$(find "$dir" -type l | sort)
if [ -n "$links" ]; then
    printf '%s\n' "$links" | while IFS= read -r p; do printf 'S-24: %s: 記号リンク\n' "$p" >&2; done
    exit 1
fi

files=$(find "$dir" -type f | sort)
markup=$(printf '%s\n' "$files" | grep -i -E '\.(html|htm|css|svg)$' || true)
[ -n "$markup" ] || { printf 'S-24: %s: html・css・svg のファイルがない\n' "$dir" >&2; exit 1; }

# scan <ファイル> <項目> <ERE>: 当たった行の番号だけを出す（値は出さない）
scan() {
    nums=$(grep -a -n -i -E -e "$3" "$1" | cut -d: -f1 || true)
    for n in $nums; do
        err "$1: $2（$n 行）"
    done
}

# 引用符は " と ' の両方を受ける
# on*= は、同じ行のタグの中、または行の中の空白・/・引用符のあとで「on…=（空白なし）」か「on… = "値"（引用符つき）」の形。
# タグが複数の行にまたがる続きの行も拾い、本文の "one = 1" には当たらない
p_on="(<[^>]*[[:space:]/\"$q]on[a-z]+[[:space:]]*=|[[:space:]/\"$q]on[a-z]+=|[[:space:]/\"$q]on[a-z]+[[:space:]]*=[[:space:]]*[\"$q])"
p_attr="(src|srcset|href|action|poster)[[:space:]]*=[[:space:]]*[\"$q]?[[:space:]]*([a-z][a-z0-9+.-]*:|//)"
# srcset の 2 つ目からの候補（コンマのあと）
p_srcset="srcset[[:space:]]*=[[:space:]]*[\"$q][^\"$q]*,[[:space:]]*([a-z][a-z0-9+.-]*:|//)"
p_import="@import[[:space:]]*(url\\()?[[:space:]]*[\"$q]?[[:space:]]*([a-z][a-z0-9+.-]*:|/)"
p_url="url\\([[:space:]]*[\"$q]?[[:space:]]*([a-z][a-z0-9+.-]*:|/)"

OLDIFS=$IFS
IFS='
'
for f in $files; do
    IFS=$OLDIFS
    scan "$f" '<script' '<script'
    case "$f" in
        *.[hH][tT][mM][lL]|*.[hH][tT][mM]|*.[sS][vV][gG]) scan "$f" 'on*=' "$p_on" ;;
    esac
    scan "$f" 'javascript:' 'javascript[[:space:]]*:'
    scan "$f" '外への src/href' "$p_attr"
    scan "$f" '外への src/href' "$p_srcset"
    scan "$f" '外への @import' "$p_import"
    scan "$f" '相対でない url(' "$p_url"
    IFS='
'
done
IFS=$OLDIFS

exit "$fail"
