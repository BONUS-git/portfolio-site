"""C7: Metrics の定義・期間・測定区分と、未計測の値の扱い（標準ライブラリだけ）。

失敗の行は `<ファイル>: <欄のパス>: C7` で、見つけた値は出さない。
スキーマで落ちたファイルにも C7 をかける [assumed]（`metrics.json` を自分で読み直す）。
型が違うときは何も出さない（スキーマの行が出る）。
- `definition`・`period`・`source` がない・文字列でない・空白だけ → その欄のパス [assumed]
- `test-pass-rate`・`ai-execution-time` は measured・not-measured・in-progress、`development-time` は
  manual・not-measured・in-progress のどれか → 外れたら `measurement` [assumed]
- `autonomous-completion-rate` の `method` に「分母」「分子」「公開の前の承認は除く」が揃う → 欠けたら `method` [assumed]
- 同じ期間の組（介入の回数と密度・不具合の 3 件数）: 組の一部が欠けたら残りの `id`、期間が違えば組の `period` [assumed]
- `measurement` が 5 つの値以外 → `measurement`
- `measurement` が `not-measured`・`in-progress`（値を持たない区分）なのに `value`・`trend` がある → その欄 [assumed]
- `value`・`trend[].value` が有限でない数（Infinity・NaN・桁あふれ）→ その欄 [assumed]
`unit` だけの未計測、`value` のない実測などは断らない [assumed]（db.md: `value` は任意）。
"""
import math
from pathlib import Path

from tools.verify import refs

MEASUREMENTS = ("measured", "estimated", "manual", "not-measured", "in-progress")
NO_VALUE = ("not-measured", "in-progress")
TEXT_KEYS = ("definition", "period", "source")
# 指標ごとに許す測定区分 [assumed]
ALLOWED_MEASUREMENT = {
    "test-pass-rate": ("measured", "not-measured", "in-progress"),
    "ai-execution-time": ("measured", "not-measured", "in-progress"),
    "development-time": ("manual", "not-measured", "in-progress"),
}
COMPLETION_ID = "autonomous-completion-rate"
COMPLETION_WORDS = ("分母", "分子", "公開の前の承認は除く")
# 期間をそろえる組 [assumed]
SAME_PERIOD_GROUPS = (
    ("intervention-count", "intervention-density"),
    ("defects-found", "defects-fixed", "defects-open"),
)


def _group_paths(items):
    """同じ期間の組の欠けと期間の違い。値は返さない。"""
    paths = []
    for group in SAME_PERIOD_GROUPS:
        found = {}
        for i, m in enumerate(items):
            if isinstance(m, dict) and m.get("id") in group and m["id"] not in found:
                found[m["id"]] = i
        if not found:
            continue
        if len(found) < len(group):
            paths.extend(f"$.metrics[{i}].id" for i in found.values())
            continue
        periods = {
            items[i].get("period")
            for i in found.values()
            if isinstance(items[i].get("period"), str)
        }
        if len(periods) > 1:
            paths.extend(f"$.metrics[{i}].period" for i in found.values())
    return paths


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
        elif isinstance(m.get("id"), str) and measurement not in ALLOWED_MEASUREMENT.get(
            m["id"], MEASUREMENTS
        ):
            paths.append(f"{base}.measurement")
        elif measurement in NO_VALUE:
            for key in ("value", "trend"):
                if key in m:
                    paths.append(f"{base}.{key}")
        if m.get("id") == COMPLETION_ID:
            method = m.get("method")
            if not isinstance(method, str) or any(w not in method for w in COMPLETION_WORDS):
                paths.append(f"{base}.method")
        if _bad_number(m.get("value")):
            paths.append(f"{base}.value")
        trend = m.get("trend")
        if isinstance(trend, list):
            for j, p in enumerate(trend):
                if isinstance(p, dict) and _bad_number(p.get("value")):
                    paths.append(f"{base}.trend[{j}].value")
    paths.extend(_group_paths(items))
    return paths


def _bad_number(v):
    """数なのに有限でない（Infinity・NaN・1e999）なら True。数でなければ False（スキーマの行が出る）。"""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return False
    try:
        return not math.isfinite(float(v))
    except OverflowError:
        return True


def check(content_dir):
    """断る行の一覧を返す。読めないときはスキーマの側が行を出すので、何も返さない。"""
    path = Path(content_dir) / "metrics.json"
    if path.is_symlink():
        return []  # 記号リンクはたどらない（layout.py・schema.py が断る）
    try:
        data = refs.load_json(path)
    except (OSError, ValueError):
        return []
    return [f"{path}: {p}: C7" for p in find_c7(data)]
