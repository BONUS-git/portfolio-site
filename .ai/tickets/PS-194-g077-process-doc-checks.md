# PS-194 G-077 進め方の要件の文書の点検を足す
状態: done
M: M2
種類: 実装
担当: ジョブ
親: PS-164
依存: なし

## 目的

REQ-200・REQ-206・REQ-216・REQ-219（NFR-016〜NFR-019）を、文書の点検とテストで確かめる。gaps の M2 の行の整理・OQ の書き方・
roadmap 3. の M2 の枠・ブリーフ 10. の追跡の表。M2 の完了の判断と、受け入れ条件を満たした事実の確かめはマスターがする（TC にしない）。

## 範囲

- 変える: 共通で読む部分 `tests/check_process_docs.py` と、テスト `tests/test_tc095_gaps_triage.py`・
  `tests/test_tc096_open_questions_form.py`・`tests/test_tc097_m2_done_frame.py`・`tests/test_tc098_brief_acceptance_trace.py`。
  TC は `.ai/tests/test-plan.md` の TC-095〜TC-098。テストは `tests.run_tests` が `test_*.py` を見つけて動かすので、`scripts/check.sh` の命令は変えない
- 変える: `.ai/INDEX.md`（足したテストのファイルの行）・`.ai/` の文書で食い違うもの
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`.ai/allocation.md`・`standards/`・`.github/`・`scripts/check.sh` の命令
- M2 の完了の判断は作らない（マスターが確かめる）

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [x] TC-095（REQ-200）のテストが通り、`sh scripts/check.sh` から動く（印は理由か出どころの列で数え、`FR-NNN`・`TC-NNN`・`PS-NNN` も印に数える。状態の列は見ない）
- [x] TC-096（REQ-216）のテストが通り、`sh scripts/check.sh` から動く
- [x] TC-097（REQ-206）のテストが通り、`sh scripts/check.sh` から動く（範囲の G-NNN は、各項目の先頭の ID と一覧の ID で、項目の文の中の参照は数えない。範囲の G-NNN がすべて gaps の M2 の行であることと、gaps の M2 の行がすべて範囲にあることの両方向）
- [x] TC-098（REQ-219）のテストが通り、`sh scripts/check.sh` から動く
- [x] 失敗の出力に行の中身を出さない（項目と ID だけ）
- [x] `sh scripts/check.sh` が通る
