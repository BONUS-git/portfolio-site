# PS-184 R-073 check_test_list の説明に TC-084 の照合が抜ける
状態: open
M: M3
種類: 文書の更新
担当: ジョブ
親: なし
依存: なし

## 目的

R-073（C-011、`.ai/reviews/0021-code-review-2026-12-25.md`）に対応する。`tests/check_test_list.py` の docstring を実装に合わせる。
直すのは docstring だけ。

## 範囲

- 変える: モジュールの docstring の「JUnit にある test_tc008〜…が一覧にある」の項を、
  「JUnit にある test_tc008〜test_tc015・test_tc066〜test_tc068・test_tc084 のテストが一覧にある [assumed]」にする
- 変えない: docstring より下のコード、`tests/verify-tests.tsv`、`scripts/check.sh`、`.ai/tests/test-plan.md`、
  `.ai/mvp.md`、`.ai/status.md`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本）

## 受け入れ確認

- [ ] その項に `test_tc084` があり、並ぶ番号が `TC_ITEM` のキーと同じ範囲である
- [ ] docstring の外が変わっていない
- [ ] `sh scripts/check.sh` が通る
