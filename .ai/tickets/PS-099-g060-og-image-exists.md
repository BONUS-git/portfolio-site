# PS-099 G-060 `og:image` のファイルの実在の点検を `--dist` に足す
状態: done
M: M1
種類: 実装
担当: ジョブ
親: なし
依存: PS-095, PS-096

## 目的

`.ai/gaps.md` G-060。TC-041（FR-036）は実在する `og:image` を求めるが、PS-082 では画像 `assets/background.jpg`（G-057）が
まだないため、`og:image` の欄・同じホスト・名前の形の点検までしか足していない。画像が入ったあとに、`og:image` の名前の
ファイルが `dist` にあることの点検とテストを `tools/verify/dist.py` に足し、TC-041 の実在の点検を満たす。

## 範囲

- 変える: `tools/verify/dist.py`・`tools/verify/__main__.py`（`og:url` のフォルダから見た `og:image` の名前のファイルが
  `--dist` の場所にあること。`--dist` でいつも動く。失敗の行は項目 `dist` とファイル名だけで、値を出さない。
  `DENY_LIST_FILE` を読まない。`--require-og-image` は使い方の誤り）
- 変える: `tests/test_tc041_ogp.py`（画像を消した一時の出力で終了の値 1・項目 `dist` になるテスト。名前に TC-041）
- 変える: `.ai/gaps.md` G-060 の理由に点検とテストを書き、`残りはない` を書く（マスターの指示。呼び出し側の
  `scripts/check.sh`・`scripts/build-site.sh` は変えない）。受け入れ確認がすべて済めば `状態: done`
- 変える: `.ai/roadmap.md` 4. の表の PS-099 の行（行はある。前に要るものは変えない）
- 変える（G-060 を「未実装」と書く記述を今の状態に直す）: `.ai/tests/test-plan.md` TC-041・`.ai/security.md` S-14・
  `.ai/api.md`・`.ai/architecture.md` の SEO・OGP の行・`.ai/INDEX.md` の `tools/verify/dist.py` の行・
  `tools/verify/dist.py` と `tests/test_tc041_ogp.py` の docstring
- 変える（秘書が写す）: `assets/background.jpg`（まだなければ。下の「依存」の `copy`）
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`assets/` のほかのファイル・`templates/`・自動の実行の定義・外の依存

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86。済んでいるかは各チケットの `状態:`）
- 写す・撮る作業が済んでいる: 置く場所のファイルがレポジトリにある。ないときは、このチケットのジョブが作業ディレクトリの直下に `.secretary-moves.json` を書き、秘書が確かめて写す・撮る。形は `{"copy": [{"from": "<レポジトリの中の元のパス>", "to": "<置く場所>"}], "shoot": [{"page": "<slug>", "width": <幅>, "height": <高さ>, "to": "<置く場所>"}]}`（画像は `copy`、スクリーンショットは `shoot`。要らない方の鍵は書かない） `[assumed]`
  - このチケットの中身: PS-093 と同じ `copy` の 1 件（`.ai/design/mock/master-images/20261211-948c3381-01.jpg` → `assets/background.jpg`）。PS-093 を待たない: `assets/background.jpg` がまだなければ、このチケットのジョブが `copy` に書き、秘書が写す（マスターの作業はない）

## 受け入れ確認

- [x] `python3 -m tools.verify --dist` が、`og:image` の名前のファイルが `dist` にないとき終了の値 1・項目 `dist` で失敗し、
      サンプルのビルドの出力では通る
- [x] `tests/test_tc041_ogp.py` に、ビルドの一時の出力から `background.jpg` を消すと失敗するテストがあり、名前に TC-041 が入っている
- [x] G-060 の残りが直っていて、行の理由に `残りはない` が書かれている
- [x] `.ai/roadmap.md` 4. の表に PS-099 の行がある
- [x] `sh scripts/check.sh` が通る
