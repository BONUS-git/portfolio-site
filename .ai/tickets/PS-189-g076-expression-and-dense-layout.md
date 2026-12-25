# PS-189 G-076 技術・AI・自律性の表現と密度の高い画面の点検を足す
状態: open
M: M2
種類: 実装
担当: ジョブ
親: PS-163
依存: PS-188

## 目的

REQ-145・REQ-146（FR-054）を、ビルドの結果の検査と CSS の点検で確かめる。4 つの表現（背景の画像・構成図・自律的な活動のタイムライン・稼働中の点）が
そろい、`<details>`・横にスクロールする囲み・縦の構成図・4〜48px の余白の段が守られる。
本物の中身で伝わるか・読みやすいかの判定はマスターがする（PS-180。撮る画面は PS-181）。

## 範囲

- 変える: `tools/verify/dist.py`（4 つの表現と `<details>`・囲み・縦の構成図の検査）・`scripts/checks/`（余白の段の点検。足すだけ。
  すでにあるファイルを変えない）
- 変える: テスト `tests/test_tc089_expression_parts.py`・`tests/test_tc090_dense_layout.py`。TC は `.ai/tests/test-plan.md` の TC-089・TC-090
- 変える: `templates/`・`assets/style.css`（点検に落ちる箇所があるときだけ。見た目を変えない直しに限る。余白の点検の対象は px を直に書いた 7px 以上の値（TC-090）で、
  2px・5px・6px の位置合わせは除く。7px 以上で段（4・8・12・16・24・32・48）の外にある margin・padding・gap の値は、今の `assets/style.css` では 2 か所だけ: `padding-left: 22px`（タイムラインの点の位置合わせ）は同じ 22px の `calc(var(--s5) - 2px)` に、`.decisions` の `margin-left: 10px`（決定の番号の位置合わせ）は同じ 10px の `calc(var(--s3) - 2px)` に書き換える）・`.ai/` の文書で食い違うもの
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`.ai/allocation.md`・`standards/`・`scripts/check.sh` の命令
- 見た目の判定は書かない。マスターが確かめるもの

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [ ] TC-089（REQ-145）のテストが通り、`sh scripts/check.sh` から動く
- [ ] TC-090（REQ-146）のテストが通り、`sh scripts/check.sh` から動く
- [ ] 失敗の出力に CSS・ページの中身を出さない
- [ ] `sh scripts/check.sh` が通る
