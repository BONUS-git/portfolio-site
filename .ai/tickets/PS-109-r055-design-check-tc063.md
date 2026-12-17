# PS-109 R-055 ⑤ のデザインの点検の記述に TC-063 を足す
状態: done
M: M2
種類: 文書の更新

## 目的

`.ai/reviews/0014-code-review-2026-12-17.md` の R-055（点検の ID C-005）。`scripts/check.sh` の check_design の呼び出しは
背景の画像の点検 TC-063 も動かすが、api.md 3.2 と architecture.md 2.1 の ⑤ にその記述がない。直すのは文書だけ。

## 範囲

- 変える: `.ai/api.md` 3.2 の入口の表と `.ai/architecture.md` 2.1 の ⑤。TC の並びを「TC-001・TC-002・TC-061・TC-040・
  TC-063・TC-065」にする
- 変える: `.ai/async.md` 3.3 の ⑤（architecture.md 2.1 と同じ順を書いているため、同じ直し）
- 変える: 同じ 3 か所に「`--require-background`（TC-064）は PS-093 が足す」を、`--require-shots` と同じ形で書く
- 変えない: コード・`scripts/check.sh`・`.ai/tests/test-plan.md`・`.ai/mvp.md`・`.ai/status.md`

## 依存

なし

## 受け入れ確認

- [x] `.ai/api.md` 3.2 と `.ai/architecture.md` 2.1 の ⑤ に TC-063 がある
- [x] 同じ 2 か所に「`--require-background`（TC-064）は PS-093 が足す」の記述がある
- [x] この変更でコード・`scripts/check.sh`・`.ai/tests/test-plan.md`・`.ai/mvp.md` が変わっていない
- [x] `sh scripts/check.sh` が通る
