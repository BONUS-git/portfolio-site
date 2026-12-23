#!/bin/sh
# ビルドの確かめ（ADR 0013・S-12）。push のたびの確認の環境の決まった形が、確認のあとに macOS で動かす入口。
# 一時の木に必要な部品を写し、偽の一覧（tests/fixtures/deny-list.fake.txt）を渡して scripts/build-site.sh を動かし、
# 出力ごと捨てる。レポジトリの dist/ は作らず・消さない。公開には使わない。
# 外の DENY_LIST_FILE は使わない（本物の一覧を読まない）。ADR 0001 の断る条件は build-site.sh が守る。
# 処理系は .python-version の版を探し、中継の python3 として PATH の先頭に置く（見つからなければ版の点検が落とす）:
#   1. PATH の python3  2. PATH の python<版>  3. RUNNER_TOOL_CACHE の Python/<版>.*  4. CI=true のときだけ brew で入れる
# パスは出さない。
set -eu
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1
unset DENY_LIST_FILE

want=$(head -n 1 .python-version 2>/dev/null | tr -d '\r' || true)

tmp=$(mktemp -d "${TMPDIR:-/tmp}/ps124.XXXXXX")
cleanup() { rm -rf "$tmp"; }
trap cleanup EXIT
trap 'exit 1' INT TERM

# $1 のコマンドが版 $want の Python か
is_want() {
    case $("$1" --version 2>&1 || true) in
        "Python $want".*) return 0 ;;
    esac
    return 1
}

find_python() {
    case $want in [0-9]*.[0-9]*) : ;; *) return 1 ;; esac
    if c=$(command -v python3 2>/dev/null) && is_want "$c"; then found=$c; return 0; fi
    if c=$(command -v "python$want" 2>/dev/null) && is_want "$c"; then found=$c; return 0; fi
    if [ -n "${RUNNER_TOOL_CACHE:-}" ]; then
        for c in "$RUNNER_TOOL_CACHE"/Python/"$want".*/*/bin/"python$want"; do
            if [ -x "$c" ] && is_want "$c"; then found=$c; return 0; fi
        done
    fi
    return 1
}

found=
if ! find_python; then
    if [ "${CI:-}" = true ] && command -v brew >/dev/null 2>&1; then
        echo "build: 処理系 $want を brew で入れる" >&2
        HOMEBREW_NO_AUTO_UPDATE=1 brew install "python@$want" >/dev/null 2>&1 || true
        if ! find_python; then
            prefix=$(brew --prefix 2>/dev/null || true)
            c="$prefix/bin/python$want"
            if [ -n "$prefix" ] && [ -x "$c" ] && is_want "$c"; then found=$c; fi
        fi
    fi
fi

if [ -n "$found" ]; then
    mkdir "$tmp/bin"
    printf '#!/bin/sh\nexec "%s" "$@"\n' "$found" > "$tmp/bin/python3"
    chmod +x "$tmp/bin/python3"
    PATH="$tmp/bin:$PATH"
    export PATH
fi

tree="$tmp/tree"
mkdir -p "$tree/scripts" "$tree/tests/fixtures"
cp scripts/build-site.sh scripts/check-python-version.sh "$tree/scripts/"
cp .python-version "$tree/.python-version"
cp tests/fixtures/deny-list.fake.txt "$tree/tests/fixtures/deny-list.fake.txt"
cp -R content schema tools templates assets "$tree/"

echo "build: 確かめのビルド（偽の一覧・出力は捨てる）" >&2
cd "$tree"
DENY_LIST_FILE="$tree/tests/fixtures/deny-list.fake.txt" sh scripts/build-site.sh
echo "build: 確かめ ok" >&2
