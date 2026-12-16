"""推移の図（SVG）と表の生成（標準ライブラリだけ）。

外への読み込みを持たない: `xmlns`・`href`・`src`・`url(`・`<script` を出さない（.ai/security.md）。
形はモック `metrics.html` の図に合わせる（viewBox 640×240。x は 48〜584、y は 204〜16）。
データの文字はすべてエスケープする。縦軸は 5 本の横線で、最小値より下から始める（図の下に断りを書く）。
"""
from tools.build.render import Markup, escape

X0, X1, Y_BOTTOM, Y_TOP = 48, 584, 204, 16
STEPS = (1, 2, 2.5, 5)
GRID_LINES = 5


def num(v):
    """数の表示。整数で書ける値は整数で出す。"""
    if float(v).is_integer():
        return str(int(v))
    return f"{v:.4f}".rstrip("0").rstrip(".")


def _nice_steps(raw):
    """raw 以上の「きりのよい」刻みを小さい順に出す。"""
    exp = -6  # 標準モジュールは増やさない（tools/build の取り込みの制限。TC-007）
    while exp < 300:
        for s in STEPS:
            step = s * 10.0 ** exp
            if step >= raw - 1e-12:
                yield step
        exp += 1


def axis(values):
    """(下端, 上端) を返す。5 本の横線の間が等しく、すべての値を含む。

    値の大きさが大きすぎて（桁あふれ・精度）軸を作れないときは ValueError（呼び出し側が 1 行で断る）。
    """
    lo_v, hi_v = min(values), max(values)
    span = (hi_v - lo_v) or 1
    if span != span or span == float("inf"):
        raise ValueError("axis overflow")
    try:
        for step in _nice_steps(span / (GRID_LINES - 1)):
            lo = ((lo_v + 1e-9) // step) * step
            hi = lo + step * (GRID_LINES - 1)
            if hi >= hi_v - 1e-9:
                if not (hi > lo) or hi - lo == float("inf") or hi != hi or lo != lo:
                    raise ValueError("axis precision")
                return lo, hi
    except (OverflowError, ZeroDivisionError):
        raise ValueError("axis overflow") from None
    raise ValueError("axis overflow")


def _xy(i, n, v, lo, hi):
    x = X0 + (X1 - X0) * i / (n - 1)
    y = Y_BOTTOM - (Y_BOTTOM - Y_TOP) * (v - lo) / (hi - lo)
    return round(x, 1), round(y, 1)


def svg(metric_id, label, unit, trend):
    """`trend`（`[{label, value}]`。2 件以上）から SVG の文字列（Markup）を返す。"""
    e = escape
    n = len(trend)
    values = [p["value"] for p in trend]
    lo, hi = axis(values)
    first, last = trend[0], trend[-1]
    out = [
        f'<svg role="img" aria-labelledby="trend-{e(metric_id)}-t trend-{e(metric_id)}-d" viewBox="0 0 640 240" width="100%">',
        f'<title id="trend-{e(metric_id)}-t">{e(label)}の推移</title>',
        f'<desc id="trend-{e(metric_id)}-d">{e(first["label"])} の {e(num(first["value"]) + unit)} から '
        f'{e(last["label"])} の {e(num(last["value"]) + unit)} まで。値は下の表にもある。</desc>',
    ]
    for k in range(GRID_LINES):
        v = lo + (hi - lo) * k / (GRID_LINES - 1)
        y = round(Y_BOTTOM - (Y_BOTTOM - Y_TOP) * k / (GRID_LINES - 1), 1)
        out.append(
            f'<line class="grid" x1="{X0}" x2="{X1}" y1="{y}" y2="{y}"/>'
            f'<text class="axis" x="{X0 - 8}" y="{y + 4}" text-anchor="end">{e(num(v) + unit)}</text>'
        )
    points = []
    for i, p in enumerate(trend):
        x, y = _xy(i, n, p["value"], lo, hi)
        points.append((x, y))
        out.append(f'<text class="axis" x="{x}" y="228" text-anchor="middle">{e(p["label"])}</text>')
    out.append('<polyline class="series" points="%s"/>' % " ".join(f"{x},{y}" for x, y in points))
    for (x, y), p in zip(points, trend):
        out.append(
            f'<circle class="dot" cx="{x}" cy="{y}" r="4"><title>{e(p["label"])}: {e(num(p["value"]) + unit)}</title></circle>'
        )
    lx, ly = points[-1]
    out.append(f'<text class="label" x="{lx + 10}" y="{ly + 5}">{e(num(last["value"]) + unit)}</text>')
    out.append("</svg>")
    return Markup("\n        ".join(out))


def table_rows(unit, trend):
    """表の行（Markup）。点の数と同じ行数。"""
    return Markup("".join(
        f'<tr><td>{escape(p["label"])}</td><td class="num">{escape(num(p["value"]) + unit)}</td></tr>' for p in trend
    ))
