#!/bin/sh
# ビルドの入口（FR-019・S-12）。版の点検 → 公開前検証 → ページの生成 → ビルドの結果の検査の順に動かし、
# どれかが落ちたら終了の値 0 でなく、出力先 dist/ を残さない。
# 拒否の一覧は環境変数 DENY_LIST_FILE（レポジトリの外のファイル）で受け、そのまま公開前検証に渡す。
# ない・空・使えない一覧では、公開前検証が断るので、ページの生成には進まない。一覧のパスと中身は出さない。
# 本物の入口。CI の macOS の段が動かすのは確かめの入口 scripts/build.sh で、偽の一覧を渡してこの入口を一時の木で動かす（ADR 0012）。
set -eu
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1

out=dist
ok=0
cleanup() { [ "$ok" = 1 ] || rm -rf "$out"; }
trap cleanup EXIT
trap 'exit 1' INT TERM

rm -rf "$out"
echo "build: 版の点検" >&2
sh scripts/check-python-version.sh
echo "build: 公開前検証" >&2
python3 -m tools.verify content
echo "build: ページの生成" >&2
python3 -m tools.build content "$out"
echo "build: ビルドの結果の検査" >&2
python3 -m tools.verify --dist "$out"
ok=1
echo "build: ok" >&2
