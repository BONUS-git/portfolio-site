# PS-188 G-076 見た目の規則と統一・動きの点検を足す
状態: open
M: M2
種類: 実装
担当: ジョブ
親: PS-163
依存: PS-179

## 目的

REQ-141・REQ-147・REQ-148（FR-053）を、CSS とビルドの結果の点検で確かめる。影・グラデーションの文字・4px を超える角丸・
カスタムプロパティの外の色・稼働中の点のほかの `animation` を断り、全ページが同じ `style.css`・同じナビ・同じ「最近の更新」の帯を持つことを確かめる。
見た目の判定（装飾過多でないか・信頼感・完成度）はマスターがする。

## 範囲

- 変える: `scripts/checks/css-rules.sh`（`assets/style.css` の規則の点検。足すだけ。`scripts/check.sh` の命令は変えない。
  すでにあるファイルを変えない）・`tools/verify/dist.py`（全ページが同じ `style.css`・同じナビ・同じ帯であることの検査）
- 変える: `.ai/design/compare.md` の M2 の観点の表に REQ-141 の行（装飾過多にならず、信頼感・完成度がある）を足す。判定は `未`。
  `tests/check_design.py` の点検（6 観点を必ず持つ。足した行で崩れない）は崩さない
- 変える: テスト `tests/test_tc087_css_rules.py`・`tests/test_tc088_site_consistency.py`。TC は `.ai/tests/test-plan.md` の TC-087・TC-088
- 変える: `assets/style.css`（点検に落ちる規則があるときだけ、その規則を直す。見た目を変えない直しに限る。
  `.nav li a[aria-current="page"]` の `box-shadow: inset 3px 0 0 var(--accent)` は、同じ見た目の `border-left: 3px solid var(--accent)` に置き換える（文字の位置が動かないよう左の `padding` を 3px 減らす）。
  角丸の点検の対象は px の値で、`border-radius: 50%` の円（稼働中の点・タイムラインの点・決定の番号・アバター）は除く（CSS は直さない。見た目は変わらない。TC-087・FR-053 と同じ書き方）。
  `mask-image` の `#000` は色でなく透明度の指定なので、点検から除く（CSS は直さない。TC-087）・`.ai/` の文書で食い違うもの
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`.ai/allocation.md`・`standards/`・`scripts/check.sh` の命令
- 判定（よい・直す）は書かない。マスターが確かめるもの（PS-180）

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [ ] TC-087（REQ-141・REQ-147・REQ-148）のテストが通り、`sh scripts/check.sh` から動く
- [ ] TC-088（REQ-147）のテストが通り、`sh scripts/check.sh` から動く
- [ ] 失敗の出力に CSS・ページの中身を出さない
- [ ] REQ-141 の行の判定の列が `未` で、ジョブが判定を書いていない
- [ ] `sh scripts/check.sh` が通る
