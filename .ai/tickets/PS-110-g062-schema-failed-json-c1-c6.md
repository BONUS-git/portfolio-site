# PS-110 G-062 スキーマで落ちた JSON にも C1〜C6 をかける
状態: done
M: M1
種類: 指摘の対応

## 目的

`.ai/reviews/0014-code-review-2026-12-17.md` の R-056。公開前検証の `run()`（`tools/verify/__main__.py`）は、layout かスキーマが
1 行でも出した JSON を loaded に入れず、そのファイルの文字列に C1〜C6 がかからない。JSON として読めたファイルは、スキーマの
誤りがあっても C1〜C6 をかける。外すのは、読めないファイル・入れ子が深さ 100 を超えるファイル・記号リンク・layout で
断ったものだけ。

## 範囲

- 変える: `tools/verify/__main__.py`（外す条件を上のとおりにする）
- 変える: `.ai/api.md` 3.2（C7 の扱いとそろえて書く）
- 足す: TC-066 の行（`.ai/tests/test-plan.md`）・`tests/test_tc066_schema_failed_texts.py`・`tests/verify-tests.tsv` の行・
  `.ai/roadmap.md` 4. の表のこのチケットの行（TC-066）
- 変えない: `.ai/mvp.md`・`.ai/status.md`

## 依存

なし

## 受け入れ確認

- [x] 1 つの欄がスキーマの上限を超え、同じファイルに C1 の形の値がある一時の入力で、スキーマの行と `C1` の行が両方出る
- [x] 読めないファイル・入れ子が深すぎるファイル・記号リンク・layout で断ったものには C1〜C6 の行が出ない
- [x] `.ai/api.md` 3.2 が C7 の扱いとそろっている
- [x] TC-066 が `tests/verify-tests.tsv` と `.ai/roadmap.md` 4. にある
- [x] `.ai/gaps.md` G-062 の理由に `残りはない（PS-110）` がある
- [x] `sh scripts/check.sh` が通る
