#!/bin/sh
# scripts/check.sh の拒否の一覧の点検（.ai/adr/0001-deny-list-outside-repo.md）のテスト。
# 一時のディレクトリに小さなレポジトリを作り、点検が通る形と失敗する形を確かめる。ネットワークなし。
# scripts/check.sh から動く。
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
fails=0

setup() {
    rm -rf "$tmp/r"
    mkdir -p "$tmp/r/scripts" "$tmp/r/.ai/tickets" "$tmp/r/tests/fixtures"
    cp "$root/scripts/check.sh" "$tmp/r/scripts/check.sh"
    echo "brief" > "$tmp/r/.ai/brief.md"
    echo "license" > "$tmp/r/LICENSE"
    mkdir -p "$tmp/r/.ai/adr"
    echo "ticket" > "$tmp/r/.ai/tickets/PS-000-deny-list-example.md"
    echo "adr" > "$tmp/r/.ai/adr/0000-deny-list-example.md"
    printf '# comment\n\nFAKE-a\nFAKE-b\n' > "$tmp/r/tests/fixtures/deny-list.fake.txt"
    # 拒否の一覧の点検のあとに環境の計画の表の点検（S-17）が動くので、通る形の表を置く
    cp "$root/tests/fixtures/environment.pass.md" "$tmp/r/.ai/environment.md"
    if [ "${1:-git}" = git ]; then
        git -C "$tmp/r" init -q
    fi
}

expect() {
    want=$1; name=$2
    if (cd "$tmp/r" && CHECK_SELFTEST=0 sh scripts/check.sh >/dev/null 2>&1); then got=pass; else got=fail; fi
    if [ "$got" = "$want" ]; then
        echo "ok   $name ($got)"
    else
        echo "NG   $name (want $want, got $got)" >&2
        fails=$((fails + 1))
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

[ "$fails" -eq 0 ] || { echo "拒否の一覧の点検のテスト: $fails 件が期待と違う" >&2; exit 1; }
echo "deny-list check tests: ok"
