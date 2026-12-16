"""公開前検証 C1（認証情報の形）・C2（個人情報の形）の規則（標準ライブラリだけ）。

どちらも文字列を NFKC に直してから照らし、当たった範囲 [(start, end)]（NFKC に直した文字列の中の位置）だけを返す。
見つけた値は返さない。PS-033（S-16。レポジトリ全体の点検）が `find_credentials` を呼ぶ。
規則は `[assumed]`（正本はこのファイル。`.ai/api.md` 3.2）。
"""
import re
import unicodedata

_CREDENTIAL_PATTERNS = (
    # 秘密鍵
    r"-----BEGIN[A-Z ]*PRIVATE KEY-----",
    # よく知られた鍵の前置き
    # （前置きの前が英数字なら当てない: `risk-management` などの語の中を避ける）
    r"(?<![A-Za-z0-9])AKIA[0-9A-Z]{8,}",
    r"(?<![A-Za-z0-9])gh[pousr]_[A-Za-z0-9]{8,}",
    r"(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{8,}",
    r"(?<![A-Za-z0-9])xox[abprs]-[A-Za-z0-9-]{8,}",
    r"(?<![A-Za-z0-9])AIza[0-9A-Za-z_-]{8,}",
    # bearer の形
    r"(?i:bearer)\s+[A-Za-z0-9._~+/=-]{20,}",
    # 代入の形（値は ASCII の記号と英数字で、数字を 1 字以上含む。説明の文を避ける）
    r"(?i:api[_-]?key|access[_-]?key|secret|token|password|passwd|pwd)\s*[:=]\s*(?=[!-~]*[0-9])[!-~]{6,}",
    r"(?:パスワード|トークン|秘密鍵)\s*[:=]\s*(?=[!-~]*[0-9])[!-~]{6,}",
    # URL の中の認証情報
    r"(?i:[a-z][a-z0-9+.-]*)://[^\s/:@]+:[^\s/@]+@",
)

_PERSONAL_PATTERNS = (
    # メールの形
    r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+",
    # 電話番号: 区切りのある形と、携帯の 11 桁
    r"(?<!\d)(?:\+81[-\s]?|0)\d{1,4}[-\s]\d{1,4}[-\s]\d{3,4}(?!\d)",
    r"(?<!\d)0[5789]0\d{8}(?!\d)",
)

_CREDENTIALS = re.compile("|".join(f"(?:{p})" for p in _CREDENTIAL_PATTERNS))
_PERSONAL = re.compile("|".join(f"(?:{p})" for p in _PERSONAL_PATTERNS))


def normalize(text):
    return unicodedata.normalize("NFKC", text)


def _spans(pattern, text):
    return [m.span() for m in pattern.finditer(normalize(text))]


def find_credentials(text):
    """C1: 認証情報の形に当たった範囲の一覧。値は返さない。"""
    return _spans(_CREDENTIALS, text)


def find_personal(text):
    """C2: 個人情報（メール・電話番号）の形に当たった範囲の一覧。値は返さない。"""
    return _spans(_PERSONAL, text)
