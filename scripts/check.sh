#!/bin/sh
# このレポジトリの確認の入り口（SEC-056）。秘書の変更のジョブは、これが通らないとマージに進めない。
# ネットワークなしで動くこと。コードとテストが増えたら、ここから動かす。
set -eu
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1

# 後始末は 1 か所にまとめる: S-16 の一覧の一時のファイルと、④ の一時の出力先（dist/ は作らない。TC-023）。
# 終了でも中断でも消す
scan_list=""
pr_list=""
build_tmp=""
updates_base=""
cleanup() {
    [ -z "$updates_base" ] || rm -f "$updates_base"
    [ -z "$scan_list" ] || rm -f "$scan_list"
    [ -z "$pr_list" ] || rm -f "$pr_list"
    [ -z "$build_tmp" ] || rm -rf "$build_tmp"
}
trap cleanup EXIT
trap 'exit 1' INT TERM

# ① 版の点検（S-19・ADR 0019）: Python のコードを動かす前に、python3 の版を .python-version と比べる
sh scripts/check-python-version.sh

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

# 拒否の一覧の置き場（.ai/adr/0020-deny-list-outside-repo-ps138.md）。本物の一覧はレポジトリの外に置く。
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

# レポジトリ全体の点検（S-16。.ai/security.md 6.）。追跡中と無視されていない未追跡のファイルに、C1（認証情報の形）と
# C4（ユーザー名を含む絶対パスの形）の規則をかける。一覧は一時のファイルを通して渡し、git の失敗が隠れないようにする。
# 失敗のときはファイル名と項目（C1・C4）だけを出し、見つけた値は出さない（.ai/api.md 3.2）。tools/ からは git を呼ばない（TC-007）
scan_list=$(mktemp)
git ls-files -z --cached --others --exclude-standard > "$scan_list" \
    || { echo "S-16: git ls-files が失敗した" >&2; exit 1; }
python3 -m tools.verify.repo_scan "$scan_list" || { echo "S-16: レポジトリ全体の点検が失敗した" >&2; exit 1; }
rm -f "$scan_list"

# 環境の計画の表の点検（S-17。.ai/security.md 6.）。秘書は .ai/environment.md の最後の節の表を読んで、マスターに道具の
# 用意を頼む（DLG-20）。表の形をここで確かめる。失敗のときはファイル名と項目（と行の番号）だけを出し、表の中身は出さない。
env_doc=.ai/environment.md
env_test=tests/check-environment.test.sh
test -f "$env_doc" || { echo "環境の計画の表の点検: $env_doc: ファイルがない" >&2; exit 1; }
env_err=$(awk '
    function trim(s) { sub(/^[ \t]+/, "", s); sub(/[ \t]+$/, "", s); return s }
    # 表の行を列に分ける。前後の | を外し、| で分ける。列の数を返し、中身は cell[] に入れる
    function split_row(line,   n, i, parts) {
        line = trim(line); sub(/^\|/, "", line); sub(/\|$/, "", line)
        n = split(line, parts, "|")
        for (i = 1; i <= n; i++) cell[i] = trim(parts[i])
        return n
    }
    BEGIN { fence = 0; last = ""; last_line = 0 }
    /^```/ { fence = !fence; next }
    fence { next }
    /^## / { last = $0; last_line = NR; delete body; nbody = 0; next }
    last_line > 0 { nbody++; body[nbody] = $0; bodyline[nbody] = NR }
    END {
        if (last != "## マスターが用意するもの") { print "最後の ## の見出しが「## マスターが用意するもの」でない（" last_line " 行）"; exit }
        start = 0
        for (i = 1; i <= nbody; i++) if (body[i] ~ /^\|/) { start = i; break }
        if (start == 0) { print "最後の節に表がない"; exit }
        want = "| 道具 | 主版 | 場所（ジョブ か CI） | 確かめ方（`<道具> --version`） | 待つチケット |"
        if (trim(body[start]) != want) { print "表の見出しの行が決まった 5 列でない（" bodyline[start] " 行）"; exit }
        if (start + 1 > nbody || body[start + 1] !~ /^\|/ || split_row(body[start + 1]) != 5) {
            print "表の区切りの行が 5 列でない（" bodyline[start] " 行の次）"; exit
        }
        for (i = 1; i <= 5; i++) if (cell[i] !~ /^:?-+:?$/) { print "表の区切りの行の形が違う（" bodyline[start + 1] " 行）"; exit }
        rows = 0
        for (i = start + 2; i <= nbody && body[i] ~ /^\|/; i++) {
            rows++; ln = bodyline[i]
            if (split_row(body[i]) != 5) { print "データの行が 5 列でない（" ln " 行）"; exit }
            if (cell[3] != "ジョブ" && cell[3] != "CI") { print "場所の列が「ジョブ」か「CI」でない（" ln " 行）"; exit }
            tool = cell[1]; gsub(/`/, "", tool)
            if (tool == "" || cell[1] != "`" tool "`") { print "道具の列が `<道具>` の形でない（" ln " 行）"; exit }
            if (cell[4] != "`" tool " --version`") { print "確かめ方の列が `<道具> --version` でない（" ln " 行）"; exit }
            if (cell[5] != "" && cell[5] !~ /^PS-[0-9][0-9][0-9]$/) { print "待つチケットの列が PS-NNN か空でない（" ln " 行）"; exit }
        }
        if (rows == 0) { print "表にデータの行がない"; exit }
    }
' "$env_doc")
[ -z "$env_err" ] || { echo "環境の計画の表の点検: $env_doc: $env_err" >&2; exit 1; }

# BONUS 側の手順の文書の点検（S-22。TC-038・TC-019）。節の見出しと必須の語があり、文書に認証情報・ホームの絶対パス・
# ホスト名・URL がない。固定の点検で、CHECK_SELFTEST=0 でも飛ばさない。失敗のときは文書のパスと項目だけを出す
python3 -m tests.check_bonus_doc docs/bonus-update.md || { echo "S-22: 手順の文書の点検が失敗した" >&2; exit 1; }

# ② `content/` の外の点検（S-15。FR-032・ADR 0014）。CHECK_PR_BASE（取り込み先の枝の名前）があるときだけ、枝の名前によらず
# 常に動く。分かれ目（git merge-base）から HEAD のコミットまでの差分に content/ の外があれば失敗にする。分かれ目が求められなくても失敗。
# 失敗のときはパスと項目だけを出し、差分の中身も CHECK_PR_BASE の値も出さない。流量の制限は持たない（読むだけの 1 回の実行）。
# S-15 のあとに S-23（content/updates.json は追記だけ）を同じ条件で動かす
if [ -n "${CHECK_PR_BASE+set}" ]; then
    case "$CHECK_PR_BASE" in
        '') echo "S-15: CHECK_PR_BASE: 空" >&2; exit 1 ;;
        -*) echo "S-15: CHECK_PR_BASE: - で始まる" >&2; exit 1 ;;
    esac
    git check-ref-format "refs/heads/$CHECK_PR_BASE" >/dev/null 2>&1 \
        || { echo "S-15: CHECK_PR_BASE: 枝の名前の形でない" >&2; exit 1; }
    pr_base=""
    for ref in "refs/remotes/origin/$CHECK_PR_BASE" "refs/heads/$CHECK_PR_BASE"; do
        if git rev-parse --verify --quiet "$ref^{commit}" >/dev/null 2>&1; then pr_base=$ref; break; fi
    done
    [ -n "$pr_base" ] || { echo "S-15: 取り込み先の枝がない（分かれ目が求められない）" >&2; exit 1; }
    pr_fork=$(git merge-base "$pr_base" HEAD 2>/dev/null) || { echo "S-15: 分かれ目が求められない" >&2; exit 1; }
    pr_list=$(mktemp)
    git diff --no-renames --name-only -z "$pr_fork" HEAD -- > "$pr_list" || { echo "S-15: git diff が失敗した" >&2; exit 1; }
    outside=$(tr '\0' '\n' < "$pr_list" | grep -v '^content/' || true)
    rm -f "$pr_list"
    pr_list=""
    if [ -n "$outside" ]; then
        printf '%s\n' "$outside" | while IFS= read -r p; do printf 'S-15: %s: content/ の外\n' "$p" >&2; done
        exit 1
    fi
    # S-23（FR-029・FR-030）: 分かれ目の content/updates.json の記録の列が、今の列の先頭に順も中身も残っている（追記だけ）。
    # 分かれ目にファイルがなければ通る。失敗のときは 1 行だけで、記録の中身は出さない。M1 は例外を置かない（G-032）
    if git cat-file -e "$pr_fork:content/updates.json" 2>/dev/null; then
        updates_base=$(mktemp)
        git cat-file blob "$pr_fork:content/updates.json" > "$updates_base" 2>/dev/null \
            || { echo "S-23: content/updates.json: 追記だけ" >&2; exit 1; }
        python3 -m tools.verify.append_only "$updates_base" content/updates.json || exit 1
        rm -f "$updates_base"
        updates_base=""
    fi
fi

# ③ 公開前検証（S-11）。外の DENY_LIST_FILE は受けず、偽の一覧を自分で渡す（.ai/api.md 3.2）。C1〜C7 を動かす
DENY_LIST_FILE="$fake_list" python3 -m tools.verify content

# ④ ページの生成と ⑤ ビルドの結果の検査（TC-023）。dist/ は作らず、一時の場所に生成して検査し、終わったら消す
build_tmp=$(mktemp -d)
python3 -m tools.build content "$build_tmp/dist" || { echo "ページの生成が失敗した" >&2; exit 1; }
python3 -m tools.verify --dist "$build_tmp/dist" || { echo "ビルドの結果の検査が失敗した" >&2; exit 1; }
# デザインの点検（TC-001・TC-002・TC-061・TC-040）。モックと合意の記述・比べの表の形・生成したページの幅の定義。
# 12 枚のスクリーンショット: --require-shots-once-placed（TC-065）は、12 枚が置かれている今は全行の実在（TC-039）を求める。
# 本物のレポジトリの TC-039 は tests/test_tc039_compare_rows.py も確かめる。
# 背景の画像（TC-063）: assets/background.jpg があればモックの画像とバイトが同じ。TC-064（画像があること）は
# run_tests の test_tc064_real_repo_background_matches_mock が確かめる。
# 固定の点検で、CHECK_SELFTEST=0 でも飛ばさない。失敗のときは相対パスと項目だけを出す
python3 -m tests.check_design --repo . --require-shots-once-placed --dist "$build_tmp/dist" || { echo "デザインの点検が失敗した" >&2; exit 1; }
rm -rf "$build_tmp"
build_tmp=""

# scripts/checks/ の点検（S-24 ほか。1 つ 1 ファイル。CLAUDE.md の「確かめを足す」）。ここのファイルはすべて sh の台本で、
# 名前の順にすべて動かし、1 つでも落ちれば失敗。固定の点検で、CHECK_SELFTEST=0 でも飛ばさない
for f in scripts/checks/*; do
    [ -f "$f" ] || continue
    sh "$f" || { echo "scripts/checks の点検が失敗した: $f" >&2; exit 1; }
done

# 上の点検の通る形と失敗する形を、一時のレポジトリで確かめる（テストの中の check.sh は CHECK_SELFTEST=0 で動く）
if [ "${CHECK_SELFTEST:-1}" != 0 ]; then
    sh "$list_test"
    sh "$env_test"
    # ⑥ Python のテスト（結果は JUnit XML で test-results/ に）
    python3 -m tests.run_tests --junit test-results/unittest.xml
    # C1〜C7 のテストの一覧の全部が動いたことの点検（TC-018。1 つ欠けても・skip があっても落ちる）
    python3 -m tests.check_test_list --list tests/verify-tests.tsv --junit test-results/unittest.xml
fi

echo "check: ok"
