#!/bin/sh
# S-27（R-075・TC-106・FR-050・REQ-076）: 職務経歴書のファイルをレポジトリに置かない点検。
# 追跡中と、無視されていない未追跡のファイルの名前を照らす。名前の規則は tools.verify.personal_docs（1 か所）。
# 使い方: sh scripts/checks/no-personal-docs.sh [<レポジトリの根>]（既定は .）。ネットワークなし。
# 失敗のときは標準エラーに `S-27: <パス>: 職務経歴書の名前` だけを出し、ファイルの中身は出さない（CI のログも公開される）。
set -eu
export LC_ALL=C
export PYTHONDONTWRITEBYTECODE=1

dir=${1:-.}
root=$(pwd)

git -C "$dir" rev-parse --is-inside-work-tree >/dev/null 2>&1 || { printf 'S-27: git の作業ツリーでない\n' >&2; exit 1; }

list=""
trap '[ -z "$list" ] || rm -f "$list"' EXIT
trap 'exit 1' INT TERM
list=$(mktemp)

git -C "$dir" ls-files -z --cached --others --exclude-standard > "$list" || { printf 'S-27: git ls-files が失敗した\n' >&2; exit 1; }

# 規則のモジュールはこのレポジトリの根から呼ぶ。対象のレポジトリが別なら、名前は対象の根からの相対
cd "$root"
python3 -m tools.verify.personal_docs "$list"
