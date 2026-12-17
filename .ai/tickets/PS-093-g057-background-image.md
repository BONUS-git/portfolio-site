# PS-093 G-057 マスターが置いた背景の画像を確かめる
状態: open
M: M1
種類: 実装

## 目的

`.ai/gaps.md` G-057。ADR 0008 は背景の画像を `assets/` に置くと決めている。ジョブは画像のバイトを写せないので、
置くのはマスター `[assumed]`（PS-104）。マスターが確かめたモックの画像 `.ai/design/mock/master-images/20261211-948c3381-01.jpg` を、
バイトそのままで `assets/background.jpg` に写してコミットしたあとの確かめだけを、このチケットが受け持つ。

## 範囲

- 変える: `scripts/check.sh` に点検を足す。`assets/background.jpg` とモックの画像を `cmp -s` で比べる。
  ないとき・違うときは失敗にし、ファイル名だけを出す。生成の出力に画像があることの点検は足さない
  （TC-041 の `og:image` の実在の点検として PS-099 だけが受け持つ。G-060）
- 変える: `.ai/design/compare.md` の「全ページに共通の違い」から背景の項を外す。G-057 の理由に `残りはない` を書く。
  `.ai/INDEX.md` に背景の画像の行（`assets/background.jpg`）を足す
- 変えない: `assets/background.jpg`（置くのはマスター。ジョブは作らず、書き換えない）・`.ai/mvp.md`・`.ai/status.md`・モック・ADR・`assets/style.css`

## 依存

- `.ai/roadmap.md` 4. の表のこのチケットの行の「前に要るもの」が done で、マスターが画像を置いていること（G-057）

## 受け入れ確認

- [ ] `scripts/check.sh` に、`assets/background.jpg` とモックの画像のバイトが同じことの点検がある
- [ ] `.ai/design/compare.md` の「全ページに共通の違い」に背景の項がない
- [ ] `.ai/gaps.md` の G-057 の理由に `残りはない` がある
- [ ] `sh scripts/check.sh` が通る
