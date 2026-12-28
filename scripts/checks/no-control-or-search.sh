#!/bin/sh
# S-26（G-077・TC-094・FR-057・REQ-173・REQ-178）: 生成したサイト（dist）に操作の経路と検索の受け口がないことの点検。
# フォーム・入力・ボタン・選択・複数行入力・検索の要素（`<form`・`<input`・`<button`・`<select`・`<textarea`・`<search`・
# `role="search"`・`type="search"`）・スクリプト・内部の接続先・外への読み込みがないこと。
# 使い方: sh scripts/checks/no-control-or-search.sh [<dist>]（レポジトリの根から）。ネットワークなし。
# 引数がなければ、一時の場所に `content` から生成して見る（`dist/`・`test-results/` は読まない・書かない。終わりに消す）。
# 失敗のときは標準エラーに `S-26: <パス>: 操作の経路と検索の受け口` だけを出し、ページの中身は出さない。
# 規則は写さず `tools.verify.dist`（`control_or_search_bad`）を呼ぶ。
set -eu
export LC_ALL=C
export PYTHONDONTWRITEBYTECODE=1

tmp=""
cleanup() {
    [ -z "$tmp" ] || rm -rf "$tmp"
}
trap cleanup EXIT
trap 'exit 1' INT TERM

if [ "$#" -ge 1 ]; then
    dist=$1
else
    tmp=$(mktemp -d)
    dist="$tmp/dist"
    python3 -m tools.build content "$dist" || { printf 'S-26: 生成に失敗した\n' >&2; exit 1; }
fi

python3 -m tools.verify.dist_control "$dist"
