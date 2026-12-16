"""C7: Metrics の定義・期間・測定区分と、未計測の値の扱い（標準ライブラリだけ）。

失敗の行は `<ファイル>: <欄のパス>: C7` で、見つけた値は出さない。
スキーマで落ちたファイルにも C7 をかける [assumed]（`metrics.json` を自分で読み直す）。
型が違うときは何も出さない（スキーマの行が出る）。
- `definition`・`period` がない・文字列でない・空白だけ → その欄のパス [assumed]
- `measurement` が 4 つの値以外 → `measurement`
- `measurement` が `not-measured` なのに `value` がある → `value`
`unit` だけの未計測、`value` のない実測などは断らない [assumed]（db.md: `value` は任意）。
"""
from pathlib import Path

from tools.verify import refs

MEASUREMENTS = ("measured", "estimated", "manual", "not-measured")
TEXT_KEYS = ("definition", "period")


def find_c7(metrics):
    """C7 に当たった欄のパスの list を返す（値は返さない）。"""
    if not isinstance(metrics, dict):
        return []
    items = metrics.get("metrics")
    if not isinstance(items, list):
        return []
    paths = []
    for i, m in enumerate(items):
        if not isinstance(m, dict):
            continue
        base = f"$.metrics[{i}]"
        for key in TEXT_KEYS:
            v = m.get(key)
            if not isinstance(v, str) or not v.strip():
                paths.append(f"{base}.{key}")
        measurement = m.get("measurement")
        if not isinstance(measurement, str) or measurement not in MEASUREMENTS:
            paths.append(f"{base}.measurement")
        elif measurement == "not-measured" and "value" in m:
            paths.append(f"{base}.value")
    return paths


def check(content_dir):
    """断る行の一覧を返す。読めないときはスキーマの側が行を出すので、何も返さない。"""
    path = Path(content_dir) / "metrics.json"
    try:
        data = refs.load_json(path)
    except (OSError, ValueError):
        return []
    return [f"{path}: {p}: C7" for p in find_c7(data)]
