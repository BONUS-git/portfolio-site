# PS-175 G-074 Metrics の自律・テスト・不具合・時間の指標を実装する
状態: done
M: M2
種類: 実装
担当: ジョブ
親: PS-161
依存: なし

## 目的

REQ-047〜REQ-052 を受ける FR-042〜FR-047 を、`content/metrics.json` のサンプルと検査と表示で作る。BONUS 側で値を集める・
生成する処理はこのレポジトリの外（FR-034・FR-040）で、ここで作るのは型・検査・表示・注記の決まりまで。

## 範囲

- 変える: `schema/metrics.schema.json`・`content/metrics.json`（架空のサンプル。`autonomous-execution-rate` の定義を実行率の
  定義に直す。`autonomous-completion-rate`・`intervention-count`・`intervention-density`・`approval-count`・不具合の 3 件数・開発時間・AI 実行時間を足し、
  `test-pass-rate` を実測にする）・`tools/verify/`（C5・C7 の点検に足りないものだけ）・`tools/build/metrics.py`・
  `content/overview.json` の抜粋（FR-018 の同じ値を保つ）
- 変える: テスト `tests/test_tc078_autonomy_metrics.py`・`tests/test_tc079_test_and_time_metrics.py`・`tests/test_tc080_defect_metrics.py`
  と `tests/verify-tests.tsv`（必要なとき）。TC は `.ai/tests/test-plan.md` の TC-078〜TC-080
- 変える: `.ai/` の文書で食い違うもの（FR-024・TC-028・TC-021 との整合。OQ-003 の答えを待つ部分は変えない）
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`.ai/allocation.md`・`standards/`・`scripts/check.sh` の命令

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [x] TC-078（REQ-047・REQ-048・REQ-049）のテストが通り、`sh scripts/check.sh` から動く
- [x] TC-079（REQ-050・REQ-052）のテストが通り、`sh scripts/check.sh` から動く
- [x] TC-080（REQ-051）のテストが通り、`sh scripts/check.sh` から動く
- [x] 完了率の算出方法の欄に、分母・分子・「公開の前の承認は除く」が書かれている（FR-043）
- [x] 介入の回数（`intervention-count`）と介入の密度（`intervention-density`）の期間が同じで、C7 がそれを確かめる（FR-044）
- [x] 値を持つ指標のサンプルは架空の値で、本物の値を置いていない
- [x] `sh scripts/check.sh` が通る
