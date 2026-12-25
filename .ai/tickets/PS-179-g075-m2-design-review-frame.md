# PS-179 G-075 M2 のデザインレビューの節と観点の表の枠を作る
状態: done
M: M2
種類: 実装
担当: ジョブ
親: PS-162
依存: なし

## 目的

REQ-134〜REQ-139（FR-051）と REQ-131（FR-052）を受ける。`.ai/design/compare.md` に M2 のデザインレビューの節を置き、
観点の表と「直しの指示」の表の枠をそろえて、その形を点検する。判定と、示し直した画面の確かめはマスターがする。

## 範囲

- 変える: `.ai/design/compare.md`（M2 のデザインレビューの節。観点の表は `.ai/design/notes.md` 3. のうち REQ-134〜REQ-139 の 6 観点を REQ の番号つきで 1 行ずつ、
  （REQ-141 の行は G-076（PS-188）が足す。REQ-140 は M1 の `## 比べ` の表で受けており、足さない）
  判定は `未`。「直しの指示」の表は見出しだけで行は 0 件）・`tests/check_design.py` の点検（TC-061 の 12 行の点検を崩さない）
- 変える: テスト `tests/test_tc082_m2_review_viewpoints.py`・`tests/test_tc083_m2_revision_rows.py`。TC は `.ai/tests/test-plan.md` の TC-082・TC-083
- 変える: `.ai/` の文書で食い違うもの（`.ai/INDEX.md` の compare.md の行など）
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`.ai/allocation.md`・`standards/`・`scripts/check.sh` の命令・`.ai/design/shots/` の既存の 12 枚
- 判定（よい・直す）は書かない。マスターが確かめるもの

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [x] TC-082（REQ-134〜REQ-139）のテストが通り、`sh scripts/check.sh` から動く
- [x] TC-083（REQ-131）のテストが通り、`sh scripts/check.sh` から動く
- [x] 判定の列がすべて `未` で、ジョブが判定を書いていない
- [x] `sh scripts/check.sh` が通る
