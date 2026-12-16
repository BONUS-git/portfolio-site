# PS-073 M1-4 ビルドと Overview
状態: done
M: M1
種類: 実装

## 目的

`.ai/roadmap.md` M1-4（F-04。FR-017〜FR-019）。ページの生成 `tools/build/`・`templates/`・`assets/`・入口 `scripts/build.sh` を作り、
公開用データ → 公開前検証 → ビルド → Overview が一続きに通るようにする。`scripts/check.sh` は一時の場所にページを生成する。
受け持つ TC は `.ai/tests/test-plan.md` の TC-020・TC-021・TC-022・TC-023・TC-050 と、部品の TC-057（テンプレートのエスケープと
Markdown の変換。S-13）。

## 範囲

- 作る: `tools/build/`（`python3 -m tools.build content <出力先>`）・`templates/`（値は必ず HTML のエスケープを通して埋める）・
  `assets/`・`templates/site.json`（`https://example.invalid/`。G-029）・Overview（`index.html`）
- 作る: `scripts/build.sh`（版の点検 → 公開前検証（`DENY_LIST_FILE` を渡す）→ ページの生成 → ビルドの結果の検査。失敗で
  `dist/` を消す）。ビルドの結果の検査（`--dist`）は、この変更では `dist` 項目の最小の形（生成物があること）を置き、
  内部への接続先・外への読み込み・スクリプトの検査は PS-082 が足す `[assumed]`
- 変える: `scripts/check.sh` に、一時の場所へのページの生成と、その場所への `--dist` の検査を足す（`dist/` を作らず、`trap` で消す）
- Overview のメトリクスの抜粋は `metric_highlights` の ID で `metrics.json` から引く（`.ai/db.md` 2.）。`metrics.html` との
  一致は PS-075 の TC-026 が確かめる
- 持ち越し: 「いまの動き」とプロジェクトの進捗の panel（`development.json` に欄がない）は G-056、背景の画像 `assets/background.jpg`
  の配置は G-057
- 変えない: `.ai/mvp.md`・`.ai/status.md`・自動の実行の定義・外の依存

## 依存

- `.ai/roadmap.md` 4. の表のこのチケットの行の「前に要るもの」が done。5. の表の M1-4 の行の「前に要るもの」が済んでいる

## 受け入れ確認

- [x] TC-020: Overview に概要・状況・特徴・抜粋・導線が出て、`<` を含む値がエスケープされるテストがある
- [x] TC-021: 抜粋が `metrics.json` から ID で引いた値・測定区分・注記と同じで、未計測の注記が出て、値を変えると同じに変わるテストがある
- [x] TC-022: `scripts/build.sh` の順と、公開前検証の失敗・ビルドの結果の検査の失敗・版の不一致・`DENY_LIST_FILE` なしのどれでも
  終了の値が 0 でなく `dist/` が残らないテストがある
- [x] TC-023: `scripts/check.sh` が一時の場所でページを生成して検査し、`dist/` を作らず、失敗しても一時の場所が消えるテストがある
- [x] TC-050: `scripts/build.sh` で `DENY_LIST_FILE` が渡らない・空・存在しない・ディレクトリ・数える行がない、のそれぞれで終了の値が
  0 でなくページの生成に進まず `dist/` が残らず、偽の一覧では公開前検証に渡り、失敗の出力に一覧の行の中身が出ないテストがある
- [x] TC-057（部品）: テンプレートの値のエスケープと足りない値の失敗、Markdown の変換と生の HTML のエスケープ、断るリンクの失敗が
  テストで確かめられている
- [x] 上のテストの名前に TC の番号が入っている
- [x] `sh scripts/check.sh` が通る
