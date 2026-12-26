# PS-196 G-101 Development の履歴の種類と整合を実装する
状態: done
M: M2
種類: 実装
担当: ジョブ
親: PS-192
依存: なし

## 目的

FR-058（REQ-079〜085・REQ-087 の C5・C6・REQ-187）を、スキーマ・表示・公開前検証・文書・テストで受ける。
Development の履歴に新機能（`feature`）と人の判断（`intervention`）の札を足し、状態・進捗・プロジェクト名の整合と
課題と解決の必須の欄を検査し、次の予定のカードと過ぎた予定の決まり、メトリクスの更新の記録を整える。

## 範囲

- 変える: `schema/development.schema.json`（`history[].kind` に `feature`・`intervention`）、`tools/`（整合の検査）、
  `templates/`（`templates/partials/` に履歴の新しい部品）、`docs/bonus-update.md`（過ぎた予定・メトリクスの更新の記録の決まり）
- 変える: テスト `tests/test_tc100_history_kinds.py`・`tests/test_tc101_development_consistency.py`・
  `tests/test_tc102_history_c5_c6.py`・`tests/test_tc103_next_card_and_stale_rule.py`・`tests/test_tc104_metrics_update_record.py`。
  TC は `.ai/tests/test-plan.md` の TC-100〜TC-104
- 変える: `.ai/` の文書で食い違うもの（図・db.md・api.md・INDEX など）
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`.ai/allocation.md`・`standards/`・`.github/`・`scripts/check.sh` の命令

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [x] TC-100〜TC-104 のテストが通り、`sh scripts/check.sh` から動く
- [x] `feature`・`intervention` の架空の行が公開前検証とビルドを通り、札つきで出る。要約のない `intervention` は失敗する
- [x] `status: done` で `progress` が 100 でない・`project` の名前が一致しない・`resolution` のない `issue` が失敗する
- [x] C5・C6 の形を混ぜた一時のデータが失敗し、失敗の出力に値を出さない
- [x] カードの「次の予定」が先頭の `next` を出し、`docs/bonus-update.md` に過ぎた予定とメトリクスの更新の記録の決まりがある
- [x] `sh scripts/check.sh` が通る
