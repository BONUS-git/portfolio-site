# PS-104 R-049 背景の画像を置く道を 1 つに決める
状態: done
M: M1
種類: 指摘の対応

## 目的

`.ai/reviews/0013-phase-evaluation-2026-12-17.md` の R-049（E-035）への対応。G-057 は「ジョブは画像のバイトを写せない」と
書くのに、`assets/background.jpg` を置く PS-093 はジョブのチケットのまま。済ませる道を 1 つに決める。

## 範囲

決めること `[assumed]`: PS-093 のジョブが `.secretary-moves.json` の `copy` に書き、秘書が、確かめたモックの画像
（`.ai/design/mock/master-images/` の背景の画像）をバイトそのままで `assets/background.jpg` に写す。ジョブ自身はバイトを写せない。
ADR 0008 の決定（背景の画像は `assets/`）は変えない。

- 変える: `.ai/gaps.md` G-057 の理由に、置く道（PS-093 の `copy`・秘書が写す）を 1 つ書く。
  G-060 に「画像が写されたあと」を書く
- 変える: `.ai/tickets/PS-093-g057-background-image.md` を、画像が置かれたあとの確かめ（バイトがモックと同じ・
  `.ai/design/compare.md` の項・帳簿。`dist/` に入ることの確かめは PS-099）だけに書き直す
- 変える: `.ai/roadmap.md` 4. の PS-093・PS-099 の行に、画像は PS-093 の `copy` で秘書が写すことを書く（PS-099 は画像が写されたあと）
- 変える: `.ai/INDEX.md` の PS-093 の行の題
- 変えない: `.ai/mvp.md`・`.ai/status.md`・ADR・モック・`assets/style.css`

## 依存

なし。

## 受け入れ確認

- [x] G-057 に、PS-093 の `copy`・秘書が写す道が 1 つに書かれている
- [x] PS-093 の範囲に、ジョブが画像のバイトを写す作業がない
- [x] `.ai/roadmap.md` 4. の PS-099 の行の前に要るものに PS-093 があり、G-060 が画像の置かれたあとと書いている
- [x] PS-093 の依存に `copy` の 1 件が書かれている
- [x] `sh scripts/check.sh` が通る
