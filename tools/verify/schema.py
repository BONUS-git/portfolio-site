"""公開用データの型の検査（標準ライブラリだけ。JSON Schema の小さな部分集合）。

動かし方: python3 -m tools.verify.schema <content のディレクトリ> <schema のディレクトリ>
終了の値: 0 = すべて合う / 1 = 合わない・読めない / 2 = 使い方の誤り。
失敗の出力は `<ファイル>: <欄のパス>: スキーマ` の形で、見つけた値は出さない。
PS-069 の入口（python3 -m tools.verify）が使う関数として置く [assumed]。
"""
import json
import re
import sys
from pathlib import Path

SECTIONS = ("overview", "development", "metrics", "architecture", "developer", "updates")

_ANNOTATIONS = {"$schema", "title", "description"}
_KEYWORDS = _ANNOTATIONS | {
    "type", "properties", "required", "items", "enum", "pattern",
    "additionalProperties", "minItems", "maxLength", "minLength",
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
        loaded = []
        for p in (cpath, spath):
            try:
                loaded.append(json.loads(p.read_text(encoding="utf-8")))
            except (OSError, ValueError):
                lines.append(f"{p}: $: スキーマ")
                loaded.append(None)
        if None in loaded:
            continue
        for ep in validate(loaded[0], loaded[1]):
            lines.append(f"{cpath}: {ep}: スキーマ")
    return lines


def main(argv):
    if len(argv) != 2:
        print("使い方: python3 -m tools.verify.schema <content> <schema>", file=sys.stderr)
        return 2
    lines = check_dirs(argv[0], argv[1])
    for line in lines:
        print(line, file=sys.stderr)
    return 1 if lines else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
