# PS-070 M1-3 公開前検証: C1〜C3 と拒否の一覧の受け渡し
状態: open
M: M1
種類: 実装

## 目的

`.ai/roadmap.md` M1-3（F-03。FR-007〜FR-009）。公開前検証の C1（認証情報の形）・C2（個人情報の形）・C3（拒否の一覧の語）を
`tools/verify/` に足し、拒否の一覧を `DENY_LIST_FILE` で受け取る。受け持つ TC は `.ai/tests/test-plan.md` の
TC-008・TC-009・TC-010・TC-011。

## 範囲

- 作る: C1・C2・C3 の検査（`tools/verify/`）と、それぞれの通る形・失敗する形のテスト（偽の値だけ。拒否の一覧は
  `tests/fixtures/deny-list.fake.txt`）
- 作る: `DENY_LIST_FILE` の受け取り。渡らない・空・読めない（存在しない・ディレクトリ）・数える行がないときは終了の値 2。
  `scripts/build.sh` が `tools.verify content` に渡す形は PS-073 が作る（`.ai/security.md` の断る条件のとおり。
  この変更では `tools.verify content` の入口で確かめる）。`scripts/check.sh` は外の `DENY_LIST_FILE` を受けず、偽の一覧を自分で渡す
- 失敗の出力は項目とファイル名だけで、見つけた値と一覧の行の中身を出さない（ADR 0001・`.ai/api.md` 3.2）
- 変えない: `.ai/mvp.md`・`.ai/status.md`・自動の実行の定義・外の依存・本物の一覧（レポジトリの外）

## 依存

- `.ai/roadmap.md` 4. の表のこのチケットの行の「前に要るもの」が done。5. の表の M1-3 の行の「前に要るもの」が済んでいる

## 受け入れ確認

- [ ] TC-008: C1 の偽の値で終了の値 1・項目 `C1` になり、サンプルが通り、値が出ないテストがある
- [ ] TC-009: C2 の偽の値で終了の値 1・項目 `C2` になり、サンプルが通り、値が出ないテストがある
- [ ] TC-010: 偽の一覧の語で終了の値 1・項目 `C3` になり、サンプルが通り、語が出ないテストがある
- [ ] TC-011: `tools.verify content` の入口で、`DENY_LIST_FILE` が渡らない・空・存在しない・ディレクトリ・数える行がない、の
  それぞれで終了の値 2 になるテストがある。`scripts/check.sh` が外の値を受けず偽の一覧を渡すことと、失敗の出力に一覧の行の中身が
  出ないことも確かめる（`scripts/build.sh` 側は PS-073 の TC-050）
- [ ] 上のテストの名前に TC の番号が入っている
- [ ] `sh scripts/check.sh` が通る
