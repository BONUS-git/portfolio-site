"""レポジトリ全体の点検 S-16（標準ライブラリだけ）。`.ai/security.md` 6.・`.ai/api.md` 3.2。

使い方: python3 -m tools.verify.repo_scan <ファイルの一覧>
一覧は NUL 区切りのパスで、`scripts/check.sh` が `git ls-files -z --cached --others --exclude-standard` で作って渡す
（`tools/` からは git を呼ばない。TC-007）。各ファイルに C1（`rules.find_credentials`）と C4 のユーザー名を含む
絶対パスの形（`rules_c4_c6.find_home_paths`）をかける。規則はここに写さず、その 2 つの関数を呼ぶ。

数えないもの `[assumed]`: `tests/fixtures/` の下のファイルと、当たった範囲の中に語の頭の `FAKE-` か `example.invalid` が
あるもの（範囲の外までは広げない）。読めないファイルは飛ばさず、UTF-8 でないものは置き換えて読み、記号リンクは指す先の文字列を照らす。
一覧の名前はバイトで受けて `os.fsdecode` で開き（UTF-8 でない名前も外さない）、出す名前は `layout.clean` を通す。
失敗のときは `S-16: <パス>: C1|C4|受け口` だけを標準エラーに出し、値・行番号・位置は出さない。
終了の値: 0 当たりなし・1 当たりあり・2 引数の誤り・一覧が読めない・一覧が 0 件。
"""
import fnmatch
import os
import re
import sys

from tools.verify.layout import clean
from tools.verify.rules import find_credentials, normalize
from tools.verify.rules_c4_c6 import find_home_paths

_FIXTURES = "tests/fixtures/"
_FAKE_MARK = re.compile(r"(?<![A-Za-z0-9])(?:FAKE-|example\.invalid)", re.ASCII)
_CHECKS = (("C1", find_credentials), ("C4", find_home_paths))
# 受け口・転送の設定のファイル名（小文字で照らす）[assumed]
_INBOUND_CONFIG_NAMES = (
    "nginx.conf", "nginx*.conf", ".htaccess", "_redirects", "httpd.conf", "apache2.conf", "haproxy.cfg", "caddyfile",
    "compose.yml", "compose.yaml", "docker-compose*.yml", "docker-compose*.yaml", "*.ovpn", "wg*.conf", "sshd_config",
)


def _read(path):
    """ファイルの中身（記号リンクは指す先の文字列）。UTF-8 でないバイトは置き換える。"""
    if os.path.islink(path):
        return os.readlink(path)
    with open(path, "rb") as f:
        return f.read().decode("utf-8", errors="replace")


def _present(path):
    """点検の対象か（消された追跡中のファイル・サブモジュールのディレクトリは対象にしない）。"""
    return os.path.lexists(path) and not (os.path.isdir(path) and not os.path.islink(path))


def _is_fake(text, span):
    return _FAKE_MARK.search(normalize(text)[span[0]:span[1]]) is not None


def is_inbound_config(rel):
    """受け口・転送の設定のファイルの名前か（内部システムへの着信接続を前提にする設定。`.ai/security.md` S-16）。"""
    name = rel.rsplit("/", 1)[-1].lower()
    return any(fnmatch.fnmatchcase(name, pattern) for pattern in _INBOUND_CONFIG_NAMES)


def scan_file(path):
    """当たった項目の名前の list（`C1`・`C4`）。値は返さない。"""
    text = _read(path)
    return [name for name, find in _CHECKS if any(not _is_fake(text, s) for s in find(text))]


def main(argv):
    if len(argv) != 1:
        print("使い方: python3 -m tools.verify.repo_scan <ファイルの一覧>", file=sys.stderr)
        return 2
    try:
        with open(argv[0], "rb") as f:
            raw = f.read()
    except OSError:
        print("S-16: ファイルの一覧が読めない", file=sys.stderr)
        return 2
    paths = sorted({p for p in raw.split(b"\0") if p})
    if not paths:
        print("S-16: ファイルの一覧が 0 件", file=sys.stderr)
        return 2
    failed = 0
    for raw_rel in paths:
        if raw_rel.startswith(_FIXTURES.encode("ascii")):
            continue
        fs = os.fsdecode(raw_rel)
        shown = clean(raw_rel.decode("utf-8", errors="replace"))
        if not _present(fs):
            continue  # 消された追跡中のファイル・サブモジュールのディレクトリ
        if is_inbound_config(shown):
            print(f"S-16: {shown}: 受け口", file=sys.stderr)
            failed += 1
        try:
            hits = scan_file(fs)
        except OSError:
            print(f"S-16: {shown}: 読めない", file=sys.stderr)
            failed += 1
            continue
        for name in hits:
            print(f"S-16: {shown}: {name}", file=sys.stderr)
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
