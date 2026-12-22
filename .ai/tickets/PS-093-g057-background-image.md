# PS-093 G-057 背景の画像を写して確かめる
状態: open
M: M1
種類: 実装
担当: ジョブ

## 目的

`.ai/gaps.md` G-057。ADR 0008 は背景の画像を `assets/` に置くと決めている。ジョブは画像のバイトを写せないので、
画像の依頼 PS-122 で、マスターがモックの画像 `.ai/design/mock/master-images/20261211-948c3381-01.jpg` と同じバイトの画像を返し、
返された画像を秘書が `assets/background.jpg` に置く。このチケットは、置かれたあとの確かめと残りの 4 つを受け持つ（画像を置くのは PS-122）。
画像がない間に `scripts/check.sh` へ「ないときは失敗」を入れるとすべてのビルドが落ちるので、2 つに分ける
（TC-061 と TC-039 の前例）。

## 範囲

画像なしで進む部分（済み）:

- 変える: `tests/check_design.py` に `check_background` と `--require-background` を足す。TC-063（部品。あればバイトが同じ、
  ないときは通す）は今の `scripts/check.sh` の呼び出しから動く。TC-064（`--require-background`。ないときも失敗）は実装とテストまで。
  比べは `cmp -s` と同じバイトの一致を Python で行い、記号リンクは断る `[assumed]`（テストで動かせるため・git の中で同じ blob を求めるため）。
  失敗の行はパスと項目だけを出す。生成の出力に画像があることの点検は足さない（TC-041 の `og:image` の実在の点検として PS-099 だけが受け持つ。G-060）
- 変える: テスト `tests/test_tc063_background_parts.py`・`tests/test_tc064_background_required.py`、`.ai/tests/test-plan.md`・`.ai/roadmap.md`・`.ai/INDEX.md`・`.ai/gaps.md`

画像を置く部分（G-057）:

- 画像そのものは PS-122 の依頼で置かれる（このチケットは置かない）
- 変える: `tests/test_tc041_ogp.py`（生成の出力に画像がないことを前提にしたテスト。`assets/background.jpg` が置かれると
  生成の出力にも入るので、画像がない場合を確かめるテストは、一時の出力から画像を消してから確かめる形に直す）

- 変える: `scripts/check.sh` の `python3 -m tests.check_design` の呼び出しに `--require-background` を足す
- 変える: `.ai/design/compare.md` の「全ページに共通の違い」から背景の項を外す。`.ai/INDEX.md` に `assets/background.jpg` の行を足す。
  G-057 の理由に `残りはない` を書き、このチケットを `done` にする
- 変えない: `assets/background.jpg` の中身（PS-122 で置かれた画像。ジョブは作らず、書き換えない）・`.ai/mvp.md`・`.ai/status.md`・モック・ADR・`assets/style.css`

## 依存

- 画像なしで進む部分: なし
- 置かれたあとの部分: `.ai/roadmap.md` 4. の表のこのチケットの行の「前に要るもの」が done であること（PS-122・PS-123 は前に要るものに入れない。背景の画像は、このチケットのジョブが次の項の `copy` に書いて秘書が写す。PS-122 は依頼の記録。G-057）
- 写す・撮る作業が済んでいる: 置く場所のファイルがレポジトリにある。ないときは、このチケットのジョブが作業ディレクトリの直下に `.secretary-moves.json` を書き、秘書が確かめて写す・撮る。形は `{"copy": [{"from": "<レポジトリの中の元のパス>", "to": "<置く場所>"}], "shoot": [{"page": "<slug>", "width": <幅>, "height": <高さ>, "to": "<置く場所>"}]}`（画像は `copy`、スクリーンショットは `shoot`。要らない方の鍵は書かない） `[assumed]`
  - このチケットの中身: `copy` が 1 件。元は `.ai/design/mock/master-images/20261211-948c3381-01.jpg`、置く場所は `assets/background.jpg`（G-057）

## 受け入れ確認

- [x] TC-063: `scripts/check.sh` から動き、テストの名前に TC-063 を含む
- [x] TC-064: ないとき・違うときに失敗するテストがあり、名前に TC-064 を含む
- [ ] `scripts/check.sh` に `--require-background` がある（G-057）
- [ ] `.ai/design/compare.md` の「全ページに共通の違い」に背景の項がない（G-057）
- [ ] `.ai/INDEX.md` に `assets/background.jpg` の行がある（G-057）
- [ ] `.ai/gaps.md` の G-057 の理由に `残りはない` がある（G-057）
- [x] `sh scripts/check.sh` が通る
