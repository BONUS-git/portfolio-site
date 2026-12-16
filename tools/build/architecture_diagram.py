"""構成図（SVG）の生成（標準ライブラリだけ）。

外への読み込みを持たない: `xmlns`・`href`・`src`・`url(`・`<script` を出さない（.ai/security.md）。
形はモック `architecture.html` の図に合わせる。横長は viewBox 760×230、縦長は 340×460。
内部の箱 1 つ（境界の左・上）と、公開の側の箱 1〜4 件を一方向の矢印でつなぐ。文字はすべてエスケープする。
"""
from tools.build.render import Markup, escape

MAX_PUBLIC = 4
TITLE_WIDE = "全体の構成: %sから、%sを経て%sへ。一方向の流れ"
TITLE_NARROW = "全体の構成（縦）: %sから%sへ。一方向の流れ"


def _e(v):
    return escape(v)


def _wide_title(flow):
    names = [p["title"] for p in flow["public"]]
    head = flow["internal"]["title"]
    if len(names) == 1:
        return f"全体の構成: {head}から{names[0]}へ。一方向の流れ"
    return TITLE_WIDE % (head, "・".join(names[:-1]), names[-1])


def _narrow_title(flow):
    return TITLE_NARROW % (flow["internal"]["title"], flow["public"][-1]["title"])


def wide(flow):
    inner = flow["internal"]
    pub = flow["public"]
    parts = [
        '<svg class="arch arch-wide" role="img" aria-labelledby="arch-t" viewBox="0 0 760 230" width="100%">',
        f'<title id="arch-t">{_e(_wide_title(flow))}</title>',
        '<rect class="zone-in" x="4" y="40" width="156" height="182" rx="4"/>',
        '<text class="zone-label" x="16" y="62">内部（公開しない）</text>',
        '<line class="border" x1="172" x2="172" y1="20" y2="226"/>',
        '<text class="zone-label" x="180" y="30">公開の境界</text>',
        '<rect class="zone-out" x="178" y="40" width="578" height="182" rx="4"/>',
        '<text class="zone-label" x="190" y="62">公開してよいものだけ</text>',
        '<rect class="box" x="18" y="96" width="128" height="72" rx="3"/>',
        f'<text class="box-t" x="82" y="126" text-anchor="middle">{_e(inner["title"])}</text>',
        f'<text class="box-s" x="82" y="148" text-anchor="middle">{_e(inner["sub"])}</text>',
        '<line class="flow" x1="148" x2="180" y1="132" y2="132"/><path class="head" d="M180 126 L188 132 L180 138 Z"/>',
    ]
    for i, box in enumerate(pub):
        x = 190 + 144 * i
        parts.append(f'<rect class="box" x="{x}" y="96" width="120" height="72" rx="3"/>')
        parts.append(f'<text class="box-t" x="{x + 60}" y="126" text-anchor="middle">{_e(box["title"])}</text>')
        parts.append(f'<text class="box-s" x="{x + 60}" y="148" text-anchor="middle">{_e(box["sub"])}</text>')
        if i < len(pub) - 1:
            parts.append(
                f'<line class="flow" x1="{x + 122}" x2="{x + 134}" y1="132" y2="132"/>'
                f'<path class="head" d="M{x + 134} 126 L{x + 142} 132 L{x + 134} 138 Z"/>'
            )
    parts.append("</svg>")
    return Markup("\n".join(parts))


def narrow(flow):
    inner = flow["internal"]
    pub = flow["public"]
    parts = [
        '<svg class="arch arch-narrow" role="img" aria-labelledby="arch-n" viewBox="0 0 340 460" width="100%">',
        f'<title id="arch-n">{_e(_narrow_title(flow))}</title>',
        '<rect class="box" x="60" y="30" width="220" height="56" rx="3"/>',
        f'<text class="box-t" x="170" y="54" text-anchor="middle">{_e(inner["title"])}</text>',
        f'<text class="box-s" x="170" y="74" text-anchor="middle">{_e(inner["sub"])}</text>',
        '<line class="border" x1="6" x2="334" y1="101" y2="101"/>',
        '<text class="zone-label" x="8" y="95">内部（公開しない）</text>',
        '<text class="zone-label" x="332" y="117" text-anchor="end">公開の境界</text>',
        '<line class="flow" x1="170" x2="170" y1="88" y2="104"/><path class="head" d="M164 104 L170 112 L176 104 Z"/>',
    ]
    for i, box in enumerate(pub):
        y = 116 + 86 * i
        parts.append(f'<rect class="box" x="60" y="{y}" width="220" height="56" rx="3"/>')
        parts.append(f'<text class="box-t" x="170" y="{y + 24}" text-anchor="middle">{_e(box["title"])}</text>')
        parts.append(f'<text class="box-s" x="170" y="{y + 44}" text-anchor="middle">{_e(box["sub"])}</text>')
        if i < len(pub) - 1:
            parts.append(
                f'<line class="flow" x1="170" x2="170" y1="{y + 58}" y2="{y + 74}"/>'
                f'<path class="head" d="M164 {y + 74} L170 {y + 82} L176 {y + 74} Z"/>'
            )
    parts.append("</svg>")
    return Markup("\n".join(parts))
