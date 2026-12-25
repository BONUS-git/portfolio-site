#!/bin/sh
# S-25（G-091・TC-099）: infra/（配信の設定の宣言のファイルの置き場。ADR 0015）の点検。
# 秘密の値・ユーザー名を含む絶対パス・ドメイン・アカウントの ID・状態のファイル・隠しのファイル・鍵のファイル・記号リンクがないことを確かめる。
# 使い方: sh scripts/checks/infra-safety.sh [<dir>]（レポジトリの根から。既定は infra）。ネットワークなし。
# 失敗のときは標準エラーに `S-25: <パス>: <項目>（<行の番号> 行）` だけを出し、当たった値は出さない（CI のログも公開される）。
# 秘密の値と絶対パスの規則は写さず、S-16（tools.verify.repo_scan）を呼ぶ。
set -eu
export LC_ALL=C
export PYTHONDONTWRITEBYTECODE=1

dir=${1:-infra}

fail=0
err() { printf 'S-25: %s\n' "$1" >&2; fail=1; }

[ -d "$dir" ] || { printf 'S-25: %s: ディレクトリがない\n' "$dir" >&2; exit 1; }

list=""
files_nul=""
scan_err=""
cleanup() {
    [ -z "$list" ] || rm -f "$list"
    [ -z "$files_nul" ] || rm -f "$files_nul"
    [ -z "$scan_err" ] || rm -f "$scan_err"
}
trap cleanup EXIT
trap 'exit 1' INT TERM

[ -f "$dir/README.md" ] || err "$dir/README.md: 置き場の説明の文書がない"

list=$(mktemp)
find "$dir" ! -path "$dir" | sort > "$list"

# 名前の点検（記号リンク・隠しのファイル・状態のファイル・鍵のファイル）
while IFS= read -r p; do
    [ -n "$p" ] || continue
    if [ -L "$p" ]; then err "$p: 記号リンク"; fi
    name=$(printf '%s' "${p##*/}" | tr 'A-Z' 'a-z')
    case "$name" in
        .*) err "$p: 隠しのファイル" ;;
    esac
    case "$name" in
        *.tfstate|*.tfstate.*|terraform.tfstate*|*.state) err "$p: 状態のファイル" ;;
        *.pem|*.key|*.p12|*.pfx|*.jks|id_rsa*|id_ed25519*|id_ecdsa*) err "$p: 鍵のファイル" ;;
    esac
done < "$list"

# 中身の点検は通常のファイルだけ（記号リンクは辿らない）
files=$(find "$dir" -type f | sort)

# scan <ファイル> <項目> <ERE>: 当たった行の番号だけを出す（値は出さない）
scan() {
    nums=$(grep -a -n -i -E -e "$3" "$1" | cut -d: -f1 | sort -un || true)
    for n in $nums; do
        err "$1: $2（$n 行）"
    done
}

# ドメイン: 拡張子と予約の名前（.invalid・.example・.test・.localhost・example.com/net/org）を除いた、ラベルを . でつないだ形 [assumed]
p_domain='([a-z0-9_-]+\.)+[a-z]{2,}'
x_domain='(\.(md|tf|tfvars|hcl|json|yml|yaml|toml|txt|sh|py|cfg|ini|lock|html|css|js|invalid|example|test|localhost)|(^|[:.])example\.(com|net|org))$'
scan_domain() {
    nums=$(grep -a -n -o -i -E -e "$p_domain" "$1" | grep -v -i -E -e "$x_domain" | cut -d: -f1 | sort -un || true)
    for n in $nums; do
        err "$1: ドメイン（$n 行）"
    done
}

# アカウントの ID: 12 桁の数字・32 桁の 16 進・UUID の形
p_acct12='(^|[^0-9])[0-9]{12}([^0-9]|$)'
p_hex32='(^|[^0-9a-f])[0-9a-f]{32}([^0-9a-f]|$)'
p_uuid='[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'

if [ -n "$files" ]; then
    OLDIFS=$IFS
    IFS='
'
    for f in $files; do
        IFS=$OLDIFS
        scan_domain "$f"
        scan "$f" 'アカウントの ID' "$p_acct12"
        scan "$f" 'アカウントの ID' "$p_hex32"
        scan "$f" 'アカウントの ID' "$p_uuid"
        IFS='
'
    done
    IFS=$OLDIFS

    # 秘密の値（C1）とユーザー名を含む絶対パス（C4）は S-16 の規則を呼ぶ。行の頭を S-25 に置き換えて出す
    files_nul=$(mktemp)
    scan_err=$(mktemp)
    find "$dir" -type f -print0 > "$files_nul"
    rc=0
    python3 -m tools.verify.repo_scan "$files_nul" 2> "$scan_err" || rc=$?
    if [ "$rc" -ne 0 ]; then
        sed 's/^S-16:/S-25:/' "$scan_err" >&2
        fail=1
    fi
fi

exit "$fail"
