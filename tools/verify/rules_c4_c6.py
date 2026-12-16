"""公開前検証 C4（内部の接続先・利用者のホームを含む絶対パス）・C5（内部チケット）・C6（構成の細部）の規則
（標準ライブラリだけ）。

どれも文字列を NFKC に直してから照らし、当たった範囲 [(start, end)]（NFKC に直した文字列の中の位置）だけを返す。
見つけた値は返さない。規則は `[assumed]`（正本はこのファイル。`.ai/api.md` 3.2）。
`find_home_paths`（C4 のうちユーザー名を含む絶対パスの形）は PS-033（S-16）が呼べるよう、単独の関数にしてある。
"""
import re as _stdlib_re

from tools.verify.rules import normalize


class re:  # noqa: N801  標準の re の薄い包み。`\w`・`\d` を ASCII だけにする（日本語の直後に空白なしで書いた値も当てるため）
    IGNORECASE = _stdlib_re.IGNORECASE
    MULTILINE = _stdlib_re.MULTILINE

    @staticmethod
    def compile(pattern, flags=0):
        return _stdlib_re.compile(pattern, flags | _stdlib_re.ASCII)


_I = re.IGNORECASE
_M = re.MULTILINE


def _spans(patterns, text):
    text = normalize(text)
    found = []
    for pattern in patterns:
        found.extend(m.span() for m in pattern.finditer(text))
    return sorted(set(found))


# ---- C4 ----

_HOME_PATHS = (
    # URL の経路の部分を避けるため、前が語・記号のときは当てない
    # 前の文字の条件は ASCII だけ（全角コロンは NFKC で `:` になるので、`:` は条件に入れない）
    # root の行の `(?:root)` は、S-16 がこのソース自体も照らし、スラッシュと root が続く文字列が
    # そのままあると当たるため（当たる形は同じ）。戻すと scripts/check.sh が落ちる。.ai/security.md 6. の S-16
    re.compile(r"(?<![\w./~-])/(?:Users|home)/[^\s/\\]+"),
    re.compile(r"(?<![\w./~-])/(?:root)(?![\w-])"),
    # file スキームの URL でも、ローカルの絶対パスならユーザー名が出る
    re.compile(r"(?<=file://)/(?:Users|home)/[^\s/\\]+", _I),
    re.compile(r"(?<=file://)/(?:root)(?![\w-])", _I),
    re.compile(r"(?<![\w])[A-Za-z]:[\\/]+Users[\\/]+[^\s\\/]+", _I),
)

_INTERNAL_HOSTS = (
    # 内部向けの末尾の名前
    re.compile(r"(?<![\w-])(?:[a-z0-9-]+\.)+(?:internal|local|corp|lan|intranet|home\.arpa)(?![\w-])", _I),
    # 内部を示す名前の段（`internal.example.invalid`）
    re.compile(r"(?<![\w.-])(?:internal|intranet|corp)\.[a-z0-9-]+\.[a-z0-9-]+", _I),
    re.compile(r"(?<![\w-])localhost(?![\w-])", _I),
    # 点のないホストの URL
    re.compile(r"(?<![\w])[a-z][a-z0-9+.-]*://[a-z0-9_-]+(?=[:/?#\s]|$)", _I),
)

_OCT = r"\d{1,3}"
_PRIVATE_ADDRESSES = (
    re.compile(
        r"(?<![\d.])(?:"
        rf"10\.{_OCT}\.{_OCT}\.{_OCT}"
        rf"|172\.(?:1[6-9]|2\d|3[01])\.{_OCT}\.{_OCT}"
        rf"|192\.168\.{_OCT}\.{_OCT}"
        rf"|127\.{_OCT}\.{_OCT}\.{_OCT}"
        rf"|169\.254\.{_OCT}\.{_OCT}"
        r")(?![\d])"
    ),
    re.compile(r"(?<![0-9A-Za-z:])f[cd][0-9a-f]{2}(?::[0-9a-f]{0,4}){2,}(?![0-9A-Za-z:])", _I),
    re.compile(r"(?<![0-9A-Za-z:])fe80(?::[0-9a-f]{0,4}){2,}(?![0-9A-Za-z:])", _I),
    re.compile(r"(?<![0-9A-Za-z:])::1(?![0-9A-Za-z:])"),
)


def find_home_paths(text):
    """C4: 利用者のホームを含む絶対パス（各 OS のホーム直下・root・ドライブ付きの Users 配下）の範囲。値は返さない。"""
    return _spans(_HOME_PATHS, text)


def find_internal_hosts(text):
    """C4: 内部のホスト名・URL の範囲。"""
    return _spans(_INTERNAL_HOSTS, text)


def find_private_addresses(text):
    """C4: プライベート・ループバック・リンクローカルのアドレスの範囲。"""
    return _spans(_PRIVATE_ADDRESSES, text)


def find_c4(text):
    return sorted(set(find_home_paths(text) + find_internal_hosts(text) + find_private_addresses(text)))


# ---- C5 ----

# 規格・形式の名前（`UTF-8` など）・偽の値の印（`FAKE-`）・この計画の段の名前（`M1-3`・`Q2-1`）は
# チケットの ID に数えない
_NOT_TICKET = r"(?:FAKE|UTF|SHA|ISO|RFC|HTTP|MD|AES|TLS|SSL|TCP|UDP|WCAG|JIS|ECMA|IPV|DES|RSA|CP|X|H|[MQ]\d{1,2})"
_TICKET_IDS = (
    re.compile(rf"(?<![A-Za-z0-9_-])(?!{_NOT_TICKET}-)[A-Z][A-Z0-9]{{1,9}}-\d{{1,6}}(?![A-Za-z0-9_-])"),
)

_TICKET_COPIES = (
    # チェックボックスの行
    re.compile(r"^[ \t]*(?:[-*+]|\d+\.)[ \t]*\[[ xX]\]", _M),
    # チケットの属性の行
    re.compile(
        r"^[ \t]*(?:状態|種類|優先度|担当者?|Status|Assignee|Reporter|Priority)[ \t]*[:：]", _M | _I),
    # チケットの節の見出し
    re.compile(
        r"^[ \t]*#{1,6}[ \t]*(?:受け入れ確認|受け入れ条件|再現手順|期待する動作|Acceptance Criteria|Steps to Reproduce"
        r"|Expected Behavior)", _M | _I),
)


def find_ticket_ids(text):
    """C5: 内部チケットの ID の形（`ABC-123`）の範囲。"""
    return _spans(_TICKET_IDS, text)


def find_ticket_copies(text):
    """C5: チケットの本文の写しの形（チェックボックス・属性の行・節の見出し）の範囲。"""
    return _spans(_TICKET_COPIES, text)


def find_c5(text):
    return sorted(set(find_ticket_ids(text) + find_ticket_copies(text)))


# ---- C6 ----

_PORTS = (
    re.compile(
        r"(?<![\w.-])(?:(?:[a-z0-9-]+\.)+[a-z]{2,}|localhost|\d{1,3}(?:\.\d{1,3}){3}):\d{2,5}(?![\w])", _I),
    re.compile(r"://[a-z0-9_-]+:\d{2,5}(?![\w])", _I),
    # 点のないホストとポートの組（`db:5432`）。時刻（`T09:00`）は `t` + 数字で始まる名前を除いて避ける
    re.compile(r"(?<![\w.:/@-])(?!t\d)[a-z][a-z0-9_-]+:\d{2,5}(?![\w:])", _I),
)

_CONFIG_CONTENTS = (
    # ENV_NAME=値
    re.compile(r"^[ \t]*[A-Z][A-Z0-9_]{2,}[ \t]*=[ \t]*\S", _M),
    # INI の節の行
    re.compile(r"^[ \t]*\[[A-Za-z][\w. -]*\][ \t]*$", _M),
    # 設定の言語のコードブロック
    re.compile(r"^[ \t]*```[ \t]*(?:ini|yaml|yml|toml|conf|cfg|env|properties|dotenv|nginx)\b", _M | _I),
    # YAML の接続・構成のキーの行（言語のないコードブロックの中の `port: 5432` など）
    re.compile(
        r"^[ \t]*(?:-[ \t]+)?(?:ports?|hosts?|hostname|listen|server_name|image|replicas|database|db_name|password"
        r"|username|endpoint)[ \t]*:[ \t]*\S", _M | _I),
    # /etc の下のパス
    re.compile(r"(?<![\w./:~-])/etc/[\w.-]+"),
)

_VERSIONED_CONFIGS = (
    # name/1.2.3・name@1.2（HTTP/1.1 のような通信の版は除く）
    re.compile(r"(?<![\w./-])(?!HTTP/)[A-Za-z][A-Za-z0-9_-]+[/@]\d+\.\d+(?:\.\d+)*(?![\w.])"),
    # 名前の次に 3 つの部分の版
    re.compile(r"(?<![\w./-])[A-Za-z][A-Za-z0-9_-]+[ \t]+v?\d+\.\d+\.\d+(?![\w.])"),
)


def find_ports(text):
    """C6: ポート番号つきの接続先（`host:5432`）の範囲。"""
    return _spans(_PORTS, text)


def find_config_contents(text):
    """C6: 設定ファイルの中身の形の範囲。"""
    return _spans(_CONFIG_CONTENTS, text)


def find_versioned_configs(text):
    """C6: 版の番号つきの構成の形の範囲。"""
    return _spans(_VERSIONED_CONFIGS, text)


def find_c6(text):
    return sorted(set(find_ports(text) + find_config_contents(text) + find_versioned_configs(text)))
