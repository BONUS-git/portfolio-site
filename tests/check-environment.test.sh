#!/bin/sh
# scripts/check.sh の環境の計画の表の点検（S-17。.ai/security.md 6.）のテスト（S-18）。
# 一時のディレクトリに小さなレポジトリを作り、tests/fixtures/environment.*.md を .ai/environment.md に写して、
# 点検が通る形と失敗する形を確かめる。ネットワークなし。利用者の git の設定に頼らない。scripts/check.sh から動く。
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
fails=0
: > "$tmp/cases"
: > "$tmp/lines"

# 利用者と OS の git の設定を読まない。外のレポジトリの値も引き継がない
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_COMMON_DIR \
    GIT_CONFIG GIT_CONFIG_PARAMETERS GIT_CONFIG_COUNT GIT_CONFIG_SYSTEM GIT_NAMESPACE 2>/dev/null || true
mkdir -p "$tmp/home"
HOME="$tmp/home"; XDG_CONFIG_HOME="$tmp/home/.config"
GIT_CONFIG_GLOBAL=/dev/null; GIT_CONFIG_NOSYSTEM=1; GIT_CEILING_DIRECTORIES="$tmp"
export HOME XDG_CONFIG_HOME GIT_CONFIG_GLOBAL GIT_CONFIG_NOSYSTEM GIT_CEILING_DIRECTORIES

fx="$root/tests/fixtures"
tab=$(printf '\t')

# record ok|NG TC 名前 メッセージ
record() {
    st=$1; tc=$2; name=$3; msg=$4
    line=$(printf '%s   %s %s (%s)' "$st" "$tc" "$name" "$msg")
    printf '%s\n' "$line" >> "$tmp/lines"
    printf '%s%s%s%s%s%s%s\n' "$st" "$tab" "$tc" "$tab" "$name" "$tab" "$msg" >> "$tmp/cases"
    if [ "$st" = ok ]; then
        echo "$line"
    else
        echo "$line" >&2
        fails=$((fails + 1))
    fi
}

setup() {
    rm -rf "$tmp/r"
    mkdir -p "$tmp/r/scripts" "$tmp/r/.ai" "$tmp/r/tests/fixtures"
    cp "$root/scripts/check.sh" "$tmp/r/scripts/check.sh"
    cp "$root/scripts/check-python-version.sh" "$tmp/r/scripts/check-python-version.sh"
    cp "$root/.python-version" "$tmp/r/.python-version"
    cp "$root/.gitignore" "$tmp/r/.gitignore"
    cp -R "$root/content" "$root/schema" "$root/tools" "$root/templates" "$root/assets" "$root/docs" "$tmp/r/"
    cp "$root/tests/__init__.py" "$root/tests/check_bonus_doc.py" "$root/tests/check_design.py" "$tmp/r/tests/"
    cp -R "$root/.ai/design" "$tmp/r/.ai/"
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
        record ok TC-051 "$name" "$got"
    else
        record NG TC-051 "$name" "want $want, got $got"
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

# TC-052（外側の実行だけ）。scripts/check.sh から動くこと、外の設定を与えて動かし直しても結果が変わらないこと
if [ -z "${ENV_TEST_INNER:-}" ]; then
    base=$(grep -E '^(ok |NG )' "$tmp/lines")
    n_base=$(printf '%s\n' "$base" | wc -l | tr -d ' ')
    h="$tmp/h"
    mkdir -p "$h"

    if grep -q -x -F 'env_test=tests/check-environment.test.sh' "$root/scripts/check.sh" \
        && grep -q -x -F '    sh "$env_test"' "$root/scripts/check.sh"; then
        record ok TC-052 "scripts/check.sh から動く" "env_test を呼ぶ行がある"
    else
        record NG TC-052 "scripts/check.sh から動く" "check.sh に呼ぶ行がない"
    fi

    # 外の設定が本当に効くことの対照。効かないなら、動かし直しは何も確かめない
    strip="env -u GIT_CONFIG_GLOBAL -u GIT_CONFIG_NOSYSTEM -u GIT_CEILING_DIRECTORIES -u XDG_CONFIG_HOME"
    mkdir -p "$h/ctl/.ai"
    git -C "$h/ctl" -c init.defaultBranch=main init -q
    touch "$h/ctl/.ai/environment.md"

    rerun() {
        name=$1; shift
        out=$($strip "$@" ENV_TEST_INNER=1 sh "$root/tests/check-environment.test.sh" 2>&1) && rc=0 || rc=$?
        got=$(printf '%s\n' "$out" | grep -E '^(ok |NG )' || true)
        if [ "$rc" -eq 0 ] && [ "$got" = "$base" ]; then
            record ok TC-052 "$name" "同じ $n_base 件・終了 0"
        else
            record NG TC-052 "$name" "結果が変わった（終了 $rc）"
        fi
    }
    hides() {
        name=$1; shift
        if [ -z "$($strip "$@" git -C "$h/ctl" ls-files --others --exclude-standard)" ]; then
            record ok TC-052 "対照: $name" ".ai/environment.md が隠れる"
        else
            record NG TC-052 "対照: $name" "外の設定が効いていない"
        fi
    }

    mkdir -p "$h/home1"
    printf '*.md\n' > "$h/excludes"
    printf '[core]\n\texcludesFile = %s/excludes\n' "$h" > "$h/gc"
    cp "$h/gc" "$h/home1/.gitconfig"
    hides "外の core.excludesFile" GIT_CONFIG_GLOBAL="$h/gc" HOME="$h/home1"
    rerun "外の core.excludesFile を与えても結果が変わらない" GIT_CONFIG_GLOBAL="$h/gc" HOME="$h/home1"
    mkdir -p "$h/xdg/git" "$h/home2"
    printf '*.md\n' > "$h/xdg/git/ignore"
    hides "XDG_CONFIG_HOME/git/ignore" XDG_CONFIG_HOME="$h/xdg" HOME="$h/home2"
    rerun "XDG_CONFIG_HOME/git/ignore を与えても結果が変わらない" XDG_CONFIG_HOME="$h/xdg" HOME="$h/home2"
    mkdir -p "$h/home3/.config/git"
    printf '*.md\n' > "$h/home3/.config/git/ignore"
    hides "HOME/.config/git/ignore" HOME="$h/home3"
    rerun "HOME/.config/git/ignore を与えても結果が変わらない" HOME="$h/home3"

    # JUnit XML
    esc() { sed -e 's/&/\&amp;/g' -e 's/</\&lt;/g' -e 's/>/\&gt;/g' -e 's/"/\&quot;/g'; }
    n=$(wc -l < "$tmp/cases" | tr -d ' ')
    mkdir -p "$root/test-results"
    {
        echo '<?xml version="1.0" encoding="UTF-8"?>'
        printf '<testsuite name="tests.check-environment" tests="%s" failures="%s" errors="0" skipped="0">\n' "$n" "$fails"
        while IFS="$tab" read -r st tc nm msg; do
            enm=$(printf '%s %s' "$tc" "$nm" | esc)
            if [ "$st" = ok ]; then
                printf '  <testcase classname="tests.check-environment" name="%s"/>\n' "$enm"
            else
                emsg=$(printf '%s' "$msg" | esc)
                printf '  <testcase classname="tests.check-environment" name="%s"><failure message="%s"/></testcase>\n' "$enm" "$emsg"
            fi
        done < "$tmp/cases"
        echo '</testsuite>'
    } > "$tmp/xml"
    mv "$tmp/xml" "$root/test-results/tc-051-052-check-environment.xml"
fi

[ "$fails" -eq 0 ] || { echo "環境の計画の表の点検のテスト: $fails 件が期待と違う" >&2; exit 1; }
echo "environment check tests: ok"
