#!/bin/sh
# scripts/check.sh の拒否の一覧の点検（.ai/adr/0020-deny-list-outside-repo-ps138.md）のテスト（TC-048）。
# 一時のディレクトリに小さなレポジトリを作り、点検が通る形と失敗する形を確かめる。ネットワークなし。
# 利用者と OS の git の設定・TMPDIR に頼らない（TC-048）。外の設定を与えて同じテストを動かし直し、結果が変わらないことも確かめる。
# 結果は test-results/tc-048-check-list.xml（JUnit XML）に書く。scripts/check.sh から動く。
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
# 天井は一時のレポジトリ（$tmp/r）の親。TMPDIR が git の作業ツリーの中でも、上の .git を拾わない [assumed]
GIT_CONFIG_GLOBAL=/dev/null; GIT_CONFIG_NOSYSTEM=1; GIT_CEILING_DIRECTORIES="$tmp"
export HOME XDG_CONFIG_HOME GIT_CONFIG_GLOBAL GIT_CONFIG_NOSYSTEM GIT_CEILING_DIRECTORIES

tab=$(printf '\t')

# record ok|NG 名前 メッセージ
record() {
    st=$1; name=$2; msg=$3
    line=$(printf '%s   TC-048 %s (%s)' "$st" "$name" "$msg")
    printf '%s\n' "$line" >> "$tmp/lines"
    printf '%s%s%s%s%s\n' "$st" "$tab" "$name" "$tab" "$msg" >> "$tmp/cases"
    if [ "$st" = ok ]; then
        echo "$line"
    else
        echo "$line" >&2
        fails=$((fails + 1))
    fi
}

setup() {
    rm -rf "$tmp/r"
    mkdir -p "$tmp/r/scripts" "$tmp/r/.ai/tickets" "$tmp/r/tests/fixtures"
    cp "$root/scripts/check.sh" "$tmp/r/scripts/check.sh"
    cp "$root/scripts/check-python-version.sh" "$tmp/r/scripts/check-python-version.sh"
    cp "$root/.python-version" "$tmp/r/.python-version"
    cp "$root/.gitignore" "$tmp/r/.gitignore"
    cp -R "$root/content" "$root/schema" "$root/tools" "$root/templates" "$root/assets" "$root/docs" "$tmp/r/"
    cp "$root/tests/__init__.py" "$root/tests/check_bonus_doc.py" "$root/tests/check_design.py" "$tmp/r/tests/"
    cp -R "$root/.ai/design" "$tmp/r/.ai/"
    echo "brief" > "$tmp/r/.ai/brief.md"
    echo "license" > "$tmp/r/LICENSE"
    mkdir -p "$tmp/r/.ai/adr"
    echo "ticket" > "$tmp/r/.ai/tickets/PS-000-deny-list-example.md"
    echo "adr" > "$tmp/r/.ai/adr/0000-deny-list-example.md"
    printf '# comment\n\nFAKE-a\nFAKE-b\n' > "$tmp/r/tests/fixtures/deny-list.fake.txt"
    # 拒否の一覧の点検のあとに環境の計画の表の点検（S-17）が動くので、通る形の表を置く
    cp "$root/tests/fixtures/environment.pass.md" "$tmp/r/.ai/environment.md"
    if [ "${1:-git}" = git ]; then
        git -C "$tmp/r" -c init.defaultBranch=main init -q
    fi
}

expect() {
    want=$1; name=$2
    if (cd "$tmp/r" && CHECK_SELFTEST=0 sh scripts/check.sh >/dev/null 2>&1); then got=pass; else got=fail; fi
    if [ "$got" = "$want" ]; then
        record ok "$name" "$got"
    else
        record NG "$name" "want $want, got $got"
    fi
}

setup; expect pass "偽の一覧だけ（題にこの語を含む ADR とチケットは数えない）"
setup; touch "$tmp/r/tests/fixtures/deny-list.txt"; expect fail "tests/fixtures/deny-list.txt を足す"
setup; touch "$tmp/r/DenyList.csv"; expect fail "DenyList.csv を足す"
setup; mkdir -p "$tmp/r/data"; touch "$tmp/r/data/customer_deny_list.json"; expect fail "deny_list を含む名前を足す"
setup; touch "$tmp/r/.ai/denylist.txt"; expect fail ".ai の下の .md でない一覧を足す"
setup; touch "$tmp/r/.ai/deny-list.md"; expect fail ".ai/deny-list.md を足す"
setup; touch "$tmp/r/.ai/customer-deny-list.md"; expect fail ".ai/customer-deny-list.md を足す"
setup; mkdir -p "$tmp/r/.ai/design"; touch "$tmp/r/.ai/design/deny-list.md"; expect fail ".ai/design/deny-list.md を足す"
setup; touch "$tmp/r/.ai/adr/deny-list.md"; expect fail ".ai/adr の下の番号のない一覧を足す"
setup; touch "$tmp/r/.ai/tickets/deny-list.md"; expect fail ".ai/tickets の下の PS-NNN でない一覧を足す"
setup; (cd "$tmp/r" && git add -A); touch "$tmp/r/tests/fixtures/deny-list.real.txt"; expect fail "追跡中のファイルのほかに未追跡の一覧"
setup; echo "顧客A" >> "$tmp/r/tests/fixtures/deny-list.fake.txt"; expect fail "FAKE- で始まらない行"
setup; echo "  FAKE-c" >> "$tmp/r/tests/fixtures/deny-list.fake.txt"; expect fail "行頭が空白の行"
setup; rm "$tmp/r/tests/fixtures/deny-list.fake.txt"; expect fail "偽の一覧がない"
setup; printf '# only\n\n' > "$tmp/r/tests/fixtures/deny-list.fake.txt"; expect fail "コメントの行だけ"
setup nogit; expect fail "git の作業ツリーでない"

# 外の設定を与えて同じテストを動かし直す（外側の実行だけ）。16 件の出力の行がまったく同じで、終了の値が 0 なら合格
if [ -z "${LIST_TEST_INNER:-}" ]; then
    base=$(grep -E '^(ok |NG )' "$tmp/lines")
    h="$tmp/h"
    mkdir -p "$h"

    # 外の設定が本当に効くことの対照。効かないなら、動かし直しは何も確かめない
    strip="env -u GIT_CONFIG_GLOBAL -u GIT_CONFIG_NOSYSTEM -u GIT_CEILING_DIRECTORIES -u XDG_CONFIG_HOME"
    mkdir -p "$h/ctl"
    git -C "$h/ctl" -c init.defaultBranch=main init -q
    touch "$h/ctl/DenyList.csv"

    rerun() {
        name=$1; shift
        out=$($strip "$@" LIST_TEST_INNER=1 sh "$root/tests/check-deny-list.test.sh" 2>&1) && rc=0 || rc=$?
        got=$(printf '%s\n' "$out" | grep -E '^(ok |NG )' || true)
        if [ "$rc" -eq 0 ] && [ "$got" = "$base" ]; then
            record ok "$name" "同じ 16 件・終了 0"
        else
            record NG "$name" "結果が変わった（終了 $rc）"
        fi
    }
    hides() {
        name=$1; shift
        if [ -z "$($strip "$@" git -C "$h/ctl" ls-files --others --exclude-standard)" ]; then
            record ok "対照: $name" "DenyList.csv が隠れる"
        else
            record NG "対照: $name" "外の設定が効いていない"
        fi
    }

    # 1. 外の core.excludesFile
    mkdir -p "$h/home1"
    printf '*.csv\n*.txt\n*.json\n' > "$h/excludes"
    printf '[core]\n\texcludesFile = %s/excludes\n' "$h" > "$h/gc"
    cp "$h/gc" "$h/home1/.gitconfig"
    hides "外の core.excludesFile" GIT_CONFIG_GLOBAL="$h/gc" HOME="$h/home1"
    rerun "外の core.excludesFile を与えても結果が変わらない" GIT_CONFIG_GLOBAL="$h/gc" HOME="$h/home1"
    # 2. 既定の $XDG_CONFIG_HOME/git/ignore
    mkdir -p "$h/xdg/git" "$h/home2"
    printf '*.csv\n*.txt\n*.json\n' > "$h/xdg/git/ignore"
    hides "XDG_CONFIG_HOME/git/ignore" XDG_CONFIG_HOME="$h/xdg" HOME="$h/home2"
    rerun "XDG_CONFIG_HOME/git/ignore を与えても結果が変わらない" XDG_CONFIG_HOME="$h/xdg" HOME="$h/home2"
    # 3. 既定の $HOME/.config/git/ignore
    mkdir -p "$h/home3/.config/git"
    printf '*.csv\n*.txt\n*.json\n' > "$h/home3/.config/git/ignore"
    hides "HOME/.config/git/ignore" HOME="$h/home3"
    rerun "HOME/.config/git/ignore を与えても結果が変わらない" HOME="$h/home3"
    # 4. TMPDIR が git の作業ツリーの中
    mkdir -p "$h/tree"
    git -C "$h/tree" -c init.defaultBranch=main init -q
    mkdir -p "$h/tree/tmp"
    if [ "$($strip git -C "$h/tree/tmp" rev-parse --is-inside-work-tree 2>/dev/null || true)" = true ]; then
        record ok "対照: TMPDIR が git の作業ツリーの中" "rev-parse が通る"
    else
        record NG "対照: TMPDIR が git の作業ツリーの中" "作業ツリーの中になっていない"
    fi
    rerun "TMPDIR が git の作業ツリーの中でも結果が変わらない" TMPDIR="$h/tree/tmp"

    # JUnit XML
    esc() { sed -e 's/&/\&amp;/g' -e 's/</\&lt;/g' -e 's/>/\&gt;/g' -e 's/"/\&quot;/g'; }
    n=$(wc -l < "$tmp/cases" | tr -d ' ')
    mkdir -p "$root/test-results"
    {
        echo '<?xml version="1.0" encoding="UTF-8"?>'
        printf '<testsuite name="tests.check-list" tests="%s" failures="%s" errors="0" skipped="0">\n' "$n" "$fails"
        while IFS="$tab" read -r st nm msg; do
            enm=$(printf 'TC-048 %s' "$nm" | esc)
            if [ "$st" = ok ]; then
                printf '  <testcase classname="tests.check-list" name="%s"/>\n' "$enm"
            else
                emsg=$(printf '%s' "$msg" | esc)
                printf '  <testcase classname="tests.check-list" name="%s"><failure message="%s"/></testcase>\n' "$enm" "$emsg"
            fi
        done < "$tmp/cases"
        echo '</testsuite>'
    } > "$tmp/xml"
    mv "$tmp/xml" "$root/test-results/tc-048-check-list.xml"
fi

[ "$fails" -eq 0 ] || { echo "拒否の一覧の点検のテスト: $fails 件が期待と違う" >&2; exit 1; }
echo "deny-list check tests: ok"
