# PS-108 R-054 architecture.md 2.1 の参照の数と⑥の順を実装にそろえる
状態: done
M: M2
種類: 文書の更新

## 目的

`.ai/reviews/0014-code-review-2026-12-17.md` の R-054（点検の ID C-004）。architecture.md 2.1 の「セクションをまたぐ
参照は 1 つだけ」と ⑥ の順が、実装（`tools/verify/refs.py`・`scripts/check.sh`）と api.md 3.1 に合っていない。
直すのは文書だけ。

## 範囲

- 変える: `.ai/architecture.md` 2.1 の公開用データの行。参照を `metric_highlights` と `status.metrics` の 2 つにする
  （`.ai/api.md` 3.1 と同じ書き方）
- 変える: `.ai/db.md` 2.。同じ食い違いなので、同じ変更で `status.metrics` を足す
- 変える: `.ai/architecture.md` 2.1 の入口の台本 ⑥。順を `scripts/check.sh` のとおり「シェルのテスト → run_tests →
  check_test_list」にする
- 変えない: コード・`scripts/check.sh`・`.ai/mvp.md`・`.ai/status.md`

## 依存

なし

## 受け入れ確認

- [x] `.ai/architecture.md` 2.1 と `.ai/db.md` 2. の参照の記述に `metric_highlights` と `status.metrics` の両方があり、
  「1 つだけ」の記述がない
- [x] `.ai/architecture.md` 2.1 の ⑥ の順が、`scripts/check.sh` の `CHECK_SELFTEST` のブロックの順と同じ
- [x] この変更でコード・`scripts/check.sh`・`.ai/mvp.md` が変わっていない
- [x] `sh scripts/check.sh` が通る
