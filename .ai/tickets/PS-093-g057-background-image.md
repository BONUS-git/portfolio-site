# PS-093 G-057 背景の画像 `assets/background.jpg` を置く
状態: open
M: M1
種類: 実装

## 目的

`.ai/gaps.md` G-057。ADR 0008 は背景の画像を `assets/` に置くと決めている。PS-073 のジョブの Bash は `sh scripts/check.sh` だけに限られ、バイトを写す手段がなく、
`assets/style.css` が指す `assets/background.jpg` がまだない。確かめたモックの画像をバイトそのままで写す。

## 範囲

- 作る: `assets/background.jpg`（`.ai/design/mock/master-images/20261211-948c3381-01.jpg` のバイトそのままのコピー。
  git の中では同じ blob）
- 変える: G-057 の理由に `残りはない` を書く。`.ai/INDEX.md` に背景の画像の行（`assets/background.jpg`）を足す
- 変える: `.ai/design/compare.md` の「全ページに共通の違い」（背景の画像がまだない、の項を外す）。スクリーンショットを撮る作業（G-059）はこのあと
- 変えない: `.ai/mvp.md`・`.ai/status.md`・モック・ADR・`assets/style.css`

## 依存

- `.ai/roadmap.md` 4. の表のこのチケットの行の「前に要るもの」が done

## 受け入れ確認

- [ ] `assets/background.jpg` があり、モックの画像とバイトが同じ
- [ ] `sh scripts/build.sh` の結果の `dist/` に `background.jpg` がある（`DENY_LIST_FILE` に偽の一覧を渡して確かめる）
- [ ] `.ai/gaps.md` の G-057 の理由に `残りはない` がある
- [ ] `sh scripts/check.sh` が通る
