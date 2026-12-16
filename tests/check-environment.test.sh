#!/bin/sh
# scripts/check.sh の環境の計画の表の点検（S-17。.ai/security.md 6.）のテスト（S-18）。
# 一時のディレクトリに小さなレポジトリを作り、tests/fixtures/environment.*.md を .ai/environment.md に写して、
# 点検が通る形と失敗する形を確かめる。ネットワークなし。利用者の git の設定に頼らない。scripts/check.sh から動く。
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
fails=0

# 利用者と OS の git の設定を読まない。外のレポジトリの値も引き継がない
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY GIT_COMMON_DIR GIT_CONFIG GIT_CONFIG_PARAMETERS 2>/dev/null || true
mkdir -p "$tmp/home"
HOME="$tmp/home"; XDG_CONFIG_HOME="$tmp/home/.config"
GIT_CONFIG_GLOBAL=/dev/null; GIT_CONFIG_NOSYSTEM=1; GIT_CEILING_DIRECTORIES="$tmp"
export HOME XDG_CONFIG_HOME GIT_CONFIG_GLOBAL GIT_CONFIG_NOSYSTEM GIT_CEILING_DIRECTORIES

fx="$root/tests/fixtures"

setup() {
    rm -rf "$tmp/r"
    mkdir -p "$tmp/r/scripts" "$tmp/r/.ai" "$tmp/r/tests/fixtures"
    cp "$root/scripts/check.sh" "$tmp/r/scripts/check.sh"
    cp "$root/scripts/check-python-version.sh" "$tmp/r/scripts/check-python-version.sh"
    cp "$root/.python-version" "$tmp/r/.python-version"
    cp "$root/.gitignore" "$tmp/r/.gitignore"
    cp -R "$root/content" "$root/schema" "$root/tools" "$root/templates" "$root/assets" "$tmp/r/"
    echo "brief" > "$tmp/r/.ai/brief.md"
    echo "license" > "$tmp/r/LICENSE"
    printf 'FAKE-a\n' > "$tmp/r/tests/fixtures/deny-list.fake.txt"
    [ -z "${1:-}" ] || cp "$fx/environment.$1.md" "$tmp/r/.ai/environment.md"
    git -C "$tmp/r" -c init.defaultBranch=main init -q
}

# 落ちる例は、この点検の、その例の項目の文言（3 つめの引数）で落ちたことも求める
# （ほかの点検やほかの項目で落ちたのを成功と数えない）
expect() {
    want=$1; name=$2; item=${3:-}
    if (cd "$tmp/r" && CHECK_SELFTEST=0 sh scripts/check.sh >/dev/null 2>"$tmp/err"); then got=pass; else got=fail; fi
    if [ "$got" = fail ] && ! grep -q -F "環境の計画の表の点検: .ai/environment.md: $item" "$tmp/err"; then got=fail-other; fi
    if [ "$got" = "$want" ]; then
        echo "ok   $name ($got)"
    else
        echo "NG   $name (want $want, got $got)" >&2
        fails=$((fails + 1))
    fi
}

setup pass;          expect pass "決まった形の表（コードのブロックの中の見出しは数えない）"
setup short-columns; expect fail "データの行の列が足りない" "データの行が 5 列でない"
setup not-last;      expect fail "マスターが用意するものの節が最後でない" "最後の ## の見出し"
setup bad-place;     expect fail "場所の列が「ジョブ」か「CI」でない" "場所の列"
setup bad-header;    expect fail "表の見出しの行が違う" "表の見出しの行"
setup no-rows;       expect fail "表にデータの行がない" "表にデータの行がない"
setup no-version;    expect fail "確かめ方の列が --version でない" "確かめ方の列"
setup bad-ticket;    expect fail "待つチケットの列が PS-NNN か空でない" "待つチケットの列"
setup;               expect fail ".ai/environment.md がない" "ファイルがない"

[ "$fails" -eq 0 ] || { echo "環境の計画の表の点検のテスト: $fails 件が期待と違う" >&2; exit 1; }
echo "environment check tests: ok"
