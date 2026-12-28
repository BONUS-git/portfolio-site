# PS-193 G-077 操作の経路と検索の受け口を持たない点検を足す
状態: done
M: M2
種類: 実装
担当: ジョブ
親: PS-164
依存: PS-190

## 目的

REQ-173・REQ-178（FR-057）を、テストで確かめる。公開サイトのビルドの結果に、BONUS を操作する経路と内部データを検索する受け口
（フォーム・入力・検索の要素・スクリプト・内部の接続先・外への読み込み）がない。
公開したサイトから内部ネットワークへつながらないことの確かめはマスターがする（G-009）。

## 範囲

- 変える: テスト `tests/test_tc094_no_control_or_search.py`。TC は `.ai/tests/test-plan.md` の TC-094
- 変える: `tools/verify/dist.py`（FR-057 の要素のうち、PS-190 が足していないものだけ。`<form`・`<input` は PS-190 が足す）
- 足す: 点検 S-26 `scripts/checks/no-control-or-search.sh` と入口 `tools/verify/dist_control.py`（`scripts/check.sh` の `scripts/checks/` の段から動く）
- 変える: `.ai/` の文書で食い違うもの
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`.ai/allocation.md`・`standards/`・`.github/`・`scripts/check.sh` の命令
- 公開したサイトから内部ネットワークへつながらないことの確かめは作らない（マスターが確かめる。G-009）

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [x] TC-094（REQ-173・REQ-178）のテストが通り、`sh scripts/check.sh` から動く
- [x] FR-057 の要素・スクリプト・内部の接続先・外への読み込みを 1 つずつ足した一時のビルドが `dist` で失敗する
- [x] 失敗の出力にページの中身を出さない
- [x] `sh scripts/check.sh` が通る
