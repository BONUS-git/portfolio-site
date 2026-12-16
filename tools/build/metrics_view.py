"""指標 1 件の見せ方（標準ライブラリだけ）。Overview の抜粋と、metrics.html（PS-075）が同じ関数を使う（TC-026 の土台）。"""

# 測定区分 → (札の文字, 札の class)。色だけに頼らず文字を入れる（モックと同じ）
CATEGORIES = {
    "measured": ("実測", "cat-m"),
    "estimated": ("推定", "cat-e"),
    "manual": ("手動入力", "cat-h"),
    "not-measured": ("未計測", "cat-n"),
    "in-progress": ("計測中", "cat-n"),  # [assumed] 札の見た目は未計測と同じ
}
# 値を持たない区分。値の代わりに札の文字を出す
NO_VALUE = ("not-measured", "in-progress")


def tile_values(metric):
    """`metrics.json` の指標 1 件から、見せる文字の辞書を返す。

    未計測・計測中は値を数で出さず、札の文字（未計測 か 計測中）を書く（`none` が真）。
    値の文字は `str(value)` で、整形しない。
    """
    cat_label, cat_class = CATEGORIES[metric["measurement"]]
    none = metric["measurement"] in NO_VALUE or "value" not in metric
    return {
        "id": metric["id"],
        "label": metric["label"],
        "value": cat_label if metric["measurement"] in NO_VALUE else ("未計測" if none else str(metric["value"])),
        "unit": "" if none else metric.get("unit", ""),
        "none": none,
        "cat_label": cat_label,
        "cat_class": cat_class,
        "period": metric["period"],
        "note": metric["note"],
    }


def card_values(metric):
    """metrics.html のカード用。`tile_values` に定義・算出方法・取得元を足す（値・区分・注記の作り方は 1 か所）。"""
    v = tile_values(metric)
    v.update(definition=metric["definition"], method=metric["method"], source=metric["source"])
    return v
