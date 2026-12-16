"""指標 1 件の見せ方（標準ライブラリだけ）。Overview の抜粋と、PS-075 の metrics.html が同じ関数を使う（TC-026 の土台）。"""

# 測定区分 → (札の文字, 札の class)。色だけに頼らず文字を入れる（モックと同じ）
CATEGORIES = {
    "measured": ("実測", "cat-m"),
    "estimated": ("推定", "cat-e"),
    "manual": ("手動入力", "cat-h"),
    "not-measured": ("未計測", "cat-n"),
}


def tile_values(metric):
    """`metrics.json` の指標 1 件から、見せる文字の辞書を返す。

    未計測は値を数で出さず「未計測」と書く（`none` が真）。値の文字は `str(value)` で、整形しない。
    """
    cat_label, cat_class = CATEGORIES[metric["measurement"]]
    none = metric["measurement"] == "not-measured" or "value" not in metric
    return {
        "id": metric["id"],
        "label": metric["label"],
        "value": "未計測" if none else str(metric["value"]),
        "unit": "" if none else metric.get("unit", ""),
        "none": none,
        "cat_label": cat_label,
        "cat_class": cat_class,
        "period": metric["period"],
        "note": metric["note"],
    }
