"""公開用データの型の検査（標準ライブラリだけ。JSON Schema の小さな部分集合）。

入口は `python3 -m tools.verify <content>`（tools/verify/__main__.py）が使う。
失敗の行は `<ファイル>: <欄のパス>: スキーマ` の形で、見つけた値は出さない。
"""
import json
import re
from pathlib import Path

SECTIONS = ("overview", "development", "metrics", "architecture", "developer", "updates")

_ANNOTATIONS = {"$schema", "title", "description"}
_KEYWORDS = _ANNOTATIONS | {
    "type", "properties", "required", "items", "enum", "pattern",
    "additionalProperties", "minItems", "maxLength", "minLength", "minimum", "maximum",
}
_TYPES = {
    "object": lambda v: isinstance(v, dict),
    "array": lambda v: isinstance(v, list),
    "string": lambda v: isinstance(v, str),
    "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
    "number": lambda v: isinstance(v, (int, float)) and not isinstance(v, bool),
    "boolean": lambda v: isinstance(v, bool),
    "null": lambda v: v is None,
}


def validate(value, schema, path="$"):
    """合わない欄のパスの一覧を返す（値は返さない）。知らないキーワードは失敗にする。"""
    errors = []
    unknown = set(schema) - _KEYWORDS
    if unknown:
        return [path]
    t = schema.get("type")
    if t is not None:
        if t not in _TYPES or not _TYPES[t](value):
            return [path]
    if "enum" in schema and value not in schema["enum"]:
        errors.append(path)
    if isinstance(value, str):
        if "pattern" in schema and re.search(schema["pattern"], value) is None:
            errors.append(path)
        if "maxLength" in schema and len(value) > schema["maxLength"]:
            errors.append(path)
        if "minLength" in schema and len(value) < schema["minLength"]:
            errors.append(path)
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(path)
        if "maximum" in schema and value > schema["maximum"]:
            errors.append(path)
    if isinstance(value, dict):
        props = schema.get("properties", {})
        for name in schema.get("required", []):
            if name not in value:
                errors.append(path)  # 欠けた欄は、親のパスを出す
        if schema.get("additionalProperties") is False:
            if set(value) - set(props):
                errors.append(path)  # 型にない欄も、親のパスを出す
        for name, sub in props.items():
            if name in value:
                errors.extend(validate(value[name], sub, f"{path}.{name}"))
    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            errors.append(path)
        if "items" in schema:
            for i, item in enumerate(value):
                errors.extend(validate(item, schema["items"], f"{path}[{i}]"))
    return sorted(set(errors), key=errors.index)


def check_dirs(content_dir, schema_dir):
    """各セクションを対応する型で確かめる。失敗の行（文字列）の一覧を返す。"""
    lines = []
    for name in SECTIONS:
        cpath = Path(content_dir) / f"{name}.json"
        spath = Path(schema_dir) / f"{name}.schema.json"
        if cpath.is_symlink():
            lines.append(f"{cpath}: $: スキーマ")  # 記号リンクは読まない（layout.py も断る）
            continue
        loaded = []
        for p in (cpath, spath):
            try:
                loaded.append(json.loads(p.read_text(encoding="utf-8")))
            except (OSError, ValueError, RecursionError):  # 深すぎる入れ子も読めない JSON と同じ
                lines.append(f"{p}: $: スキーマ")
                loaded.append(None)
        if None in loaded:
            continue
        for ep in validate(loaded[0], loaded[1]):
            lines.append(f"{cpath}: {ep}: スキーマ")
    return lines


