#!/bin/sh
# このレポジトリの確認の入り口（SEC-056）。秘書の変更のジョブは、これが通らないとマージに進めない。
# ネットワークなしで動くこと。コードとテストが増えたら、ここから動かす。
set -eu
cd "$(dirname "$0")/.."

test -s .ai/brief.md
test -s LICENSE
for f in .ai/*.md .ai/adr/*.md .ai/reviews/*.md .ai/diagrams/*.md; do
    [ -e "$f" ] || continue
    test -s "$f" || { echo "空の文書: $f" >&2; exit 1; }
done

# 図（.ai/diagrams/<種類>-<名前>.md）: 対応する FR・ADR・「確かめた M」の行と、Mermaid のブロックがちょうど 1 つある
for f in .ai/diagrams/*.md; do
    [ -e "$f" ] || continue
    for key in '- FR: ' '- ADR: ' '- 確かめた M: '; do
        grep -q -F -e "$key" "$f" || { echo "図に「$key」の行がない: $f" >&2; exit 1; }
    done
    blocks=$(grep -c -x '```mermaid' "$f" || true)
    [ "$blocks" -eq 1 ] || { echo "図の Mermaid のブロックが 1 つでない（$blocks 個）: $f" >&2; exit 1; }
done

# 拒否の一覧の置き場（.ai/adr/0001-deny-list-outside-repo.md）。本物の一覧はレポジトリの外に置く。
# 失敗のときも一覧の行の中身は出さない（CI のログも公開される）。
fake_list=tests/fixtures/deny-list.fake.txt
list_test=tests/check-deny-list.test.sh
git rev-parse --is-inside-work-tree >/dev/null 2>&1 \
    || { echo "拒否の一覧の点検: git の作業ツリーでない" >&2; exit 1; }
# 1) 拒否の一覧の形のファイルが偽の一覧のほかにない（追跡中と、無視されていない未追跡のファイル）。
#    題としてこの語を含む ADR（.ai/adr/NNNN-*deny-list*.md）とチケット（.ai/tickets/PS-NNN-*deny-list*.md）だけは数えない
others=$(git ls-files --cached --others --exclude-standard \
    | grep -i -E 'deny[-_]?list' \
    | grep -v -E '^\.ai/adr/[0-9]{4}-[a-z0-9-]*deny-list[a-z0-9-]*\.md$' \
    | grep -v -E '^\.ai/tickets/PS-[0-9]{3}-[a-z0-9-]*deny-list[a-z0-9-]*\.md$' \
    | grep -v -x -F -e "$fake_list" -e "$list_test" || true)
if [ -n "$others" ]; then
    echo "拒否の一覧の形のファイルが $fake_list のほかにある（本物の一覧はレポジトリの外に置く）:" >&2
    printf '%s\n' "$others" >&2
    exit 1
fi
# 2) 偽の一覧があり、数える行（空行と # で始まる行を除く）が 1 行以上で、すべて FAKE- で始まる
test -f "$fake_list" || { echo "偽の拒否の一覧がない: $fake_list" >&2; exit 1; }
counted=$(grep -c -v -E '^(#|[[:space:]]*$)' "$fake_list" || true)
[ "$counted" -ge 1 ] || { echo "偽の拒否の一覧に数える行がない: $fake_list" >&2; exit 1; }
not_fake=$(grep -v -E '^(#|[[:space:]]*$)' "$fake_list" | grep -c -v '^FAKE-' || true)
[ "$not_fake" -eq 0 ] \
    || { echo "偽の拒否の一覧に FAKE- で始まらない行が $not_fake 行ある: $fake_list" >&2; exit 1; }
# 上の点検の通る形と失敗する形を、一時のレポジトリで確かめる（テストの中の check.sh は CHECK_SELFTEST=0 で動く）
if [ "${CHECK_SELFTEST:-1}" != 0 ]; then
    sh "$list_test"
fi

echo "check: ok"
