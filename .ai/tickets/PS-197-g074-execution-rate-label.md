# PS-197 G-074 自律実行率の表示名を実行率の名前に直す
状態: done
M: M2
種類: 実装
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-074 の残り。`content/metrics.json` の `autonomous-execution-rate` の `label` が「自動で完了した変更の割合（架空）」の
まま残っている。FR-042（`.ai/requirements.md`）と REQ-047（`.ai/allocation.md`）は、この表示名を完了率の意味が混ざるので直すと名指している。
定義と算出方法は PS-175 で実行率に直っているが、表示名が完了率の意味のままなので、実行率の名前に直す
（例「自律実行率（架空）」`[assumed]`）。自律完了率（FR-043）の表示名と区別できるようにする。

済んでいること（触れない）: FR-042〜FR-049 と TC-076〜TC-080（PS-161）、Metrics の実装・定義の文・C7・TC-078〜TC-080・
`approval-count` と「公開の前の承認は除く」（PS-175）、REQ-004・REQ-015 と TC-076・TC-077（PS-176）。

## 範囲

- 変える:
  - `content/metrics.json` の `autonomous-execution-rate` の `label`
  - `tests/test_tc078_autonomy_metrics.py` に表示名を確かめる項目を足す（TC-078 の文に足りなければ `.ai/tests/test-plan.md` の文も）
  - `.ai/requirements.md` FR-042 の「今のサンプルの…直す」の文を、今の状態の文にする
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`.ai/allocation.md`・モック・`standards/`・`.github/`・`scripts/check.sh` の命令

## 受け入れ確認

- [x] 表示名に「自動で完了した変更の割合」がなく、「実行率」を含む
- [x] 表示名が自律完了率の表示名と違い、「完了」の語を含まない
- [x] `content/`・生成したサイト（`metrics.html`・Overview）・`.ai/requirements.md` FR-042 に、旧い表示名（完了率の意味の文字列）がない
  （`.ai/allocation.md` REQ-047 の文は秘書が直すので、ここでは数えない）
- [x] TC-078 のテストが表示名の確かめを含み、`scripts/check.sh` から通る
- [x] `metrics.html` と Overview の抜粋（TC-021）に新しい表示名が出る
- [x] `sh scripts/check.sh` が通る
