# PS-092 G-056 Overview の「いまの動き」とプロジェクトの進捗の panel
状態: open
M: M1
種類: 実装

## 目的

`.ai/gaps.md` G-056。PS-073 の Overview は「いまの動き」（タイムライン）とプロジェクトの進捗の panel を出していない。
`development.json` の欄（`history`・`projects[].progress`）は `.ai/db.md` 3.1 に決まっているので、そこから
この 2 つの panel を Overview に足す。
受け持つ TC は `.ai/tests/test-plan.md` の TC-058。

## 範囲

- 作る: `templates/` の panel と `tools/build/overview.py` の読み込み（`development.json` の決まった欄から。値は必ずエスケープを通す）
- 作る: TC-058 のテスト（「いまの動き」と進捗の panel。`<` を含む値のエスケープを含む）。TC-020 の文と受け持ち（PS-073）は変えない
- 変える: `.ai/design/notes.md`（生成したページでモックと違えるところ）を今の状態に直す
- 変える: `.ai/design/compare.md` の Overview の行（「違い」から「いまの動き」とプロジェクトの進捗の panel がまだないことを外す）
- 変える: G-056 の理由に `残りはない` を書く
- 変えない: `.ai/mvp.md`・`.ai/status.md`・モック・自動の実行の定義・外の依存

## 依存

- `.ai/roadmap.md` 4. の表のこのチケットの行の「前に要るもの」が done（`development.json` の欄は `.ai/db.md` 3.1 に決まっている）

## 受け入れ確認

- [ ] TC-058: Overview に「いまの動き」と進捗の panel が `development.json` から出て、`<` を含む値がエスケープされるテストがある
- [ ] `.ai/gaps.md` の G-056 の理由に `残りはない` がある
- [ ] 上のテストの名前に TC の番号が入っている
- [ ] `sh scripts/check.sh` が通る
