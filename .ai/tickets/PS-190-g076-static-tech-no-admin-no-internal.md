# PS-190 G-076 静的サイトの技術と管理機能・内部データを持たないことの点検を足す
状態: done
M: M2
種類: 実装
担当: ジョブ
親: PS-163
依存: なし

## 目的

REQ-153（FR-055）・REQ-171・REQ-172（FR-056）を、テストで確かめる。静的サイトの技術は ADR 0013（採用）で、外の依存とほかのビルドの入口がない。
公開サイトの出力に管理・ログイン・フォーム・スクリプト・HTML と CSS と画像以外のファイルがなく、内部の設定の欄とチケットの ID を混ぜた更新は公開前検証で失敗する。
配信したサイトでの確かめはマスターがする（G-009）。

## 範囲

- 変える: テスト `tests/test_tc091_static_site_tech.py`・`tests/test_tc092_no_admin_output.py`・`tests/test_tc093_no_internal_fields.py`。
  TC は `.ai/tests/test-plan.md` の TC-091・TC-092・TC-093
- 変える: `tools/verify/dist.py`（出力のファイルの種類と管理・ログインのページの検査が足りないときだけ）・`.ai/` の文書で食い違うもの
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`.ai/allocation.md`・`standards/`・`.github/`・`scripts/check.sh` の命令
- 配信したサイトの確かめと、本番に配信したファイルの一致は作らない（マスターが確かめる。G-009）

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [x] TC-091（REQ-153）のテストが通り、`sh scripts/check.sh` から動く
- [x] TC-092（REQ-171）のテストが通り、`sh scripts/check.sh` から動く
- [x] TC-093（REQ-172）のテストが通り、`sh scripts/check.sh` から動く
- [x] 失敗の出力にページ・値の中身を出さない
- [x] `sh scripts/check.sh` が通る
