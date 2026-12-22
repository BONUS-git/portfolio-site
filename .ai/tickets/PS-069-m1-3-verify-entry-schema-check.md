# PS-069 M1-3 公開前検証: 入口とスキーマの検査
状態: done
M: M1
種類: 実装

## 目的

`.ai/roadmap.md` M1-3（F-03。FR-014・FR-006）。公開前検証の入口 `python3 -m tools.verify content` と、スキーマの検査
（`metrics.json` の `id` の重なり・`metric_highlights` の重なり・`metrics.json` にない ID を含む）を作り、`scripts/check.sh` から
動かす。受け持つ TC は `.ai/tests/test-plan.md` の TC-007・TC-016・TC-017。

## 範囲

- 作る: `tools/verify/`（入口・終了の値 0/1/2・失敗の行 `<ファイル>: <欄のパス>: <項目>`・見つけた値を出さない）。
  PS-068 の型の検査（`tools/verify/schema.py` の `validate`・`check_dirs`）を引き継ぐ（`.ai/api.md` 3.2）。
  `scripts/check.sh` の暫定の段 `python3 -m tools.verify.schema content schema` を、入口 `python3 -m tools.verify content` に置き換える
- 作る: `content/text/` の外を指すパス（`..`・絶対パス・URL）を断る検査
- 作る: `tools/` が読む場所と import を確かめる固定のテスト（ネットワーク・DB のライブラリを使わない）
- 変える: `scripts/check.sh` の段に公開前検証（偽の一覧を自分で `DENY_LIST_FILE` に渡す）とテストを足す。
  C1〜C7 の検査は PS-070〜PS-072 が足すので、この変更では入口とスキーマの検査だけ動かす
- 変えない: `.ai/mvp.md`・`.ai/status.md`・自動の実行の定義・外の依存

## 依存

- `.ai/roadmap.md` 4. の表のこのチケットの行の「前に要るもの」が done。5. の表の M1-3 の行の「前に要るもの」が済んでいる

## 受け入れ確認

- [x] TC-007: `tools/` がネットワークと DB の標準ライブラリを import せず、`content/text/` の外のパスをスキーマの検査で断ることをテストが確かめる
- [x] TC-016: サンプルで終了の値 0、スキーマに合わないデータで終了の値 1・項目 `スキーマ`、引数の誤りで終了の値 2 になるテストがある
- [x] TC-017: `id` の重なり・`metric_highlights` の重なり・`metrics.json` にない ID で終了の値 1・項目 `スキーマ` になるテストと、通る形のテストがある
- [x] 失敗の出力に見つけた値が出ないことをテストが確かめる
- [x] 上のテストの名前に TC の番号が入っている
- [x] `sh scripts/check.sh` が通る
