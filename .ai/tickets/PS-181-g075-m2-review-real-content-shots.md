# PS-181 G-075 本物の中身で生成したページのスクリーンショットを撮る
状態: open
M: M2
種類: 実装
担当: ジョブ
親: PS-162
依存: PS-179, PS-204

## 目的

FR-051 が前提にする「本物の中身で生成したページのスクリーンショット」を `.ai/design/shots/` に残し、
`.ai/design/compare.md` の M2 の観点の表の「見る画面」の列から指す。マスターが判定する（PS-180）ための画面をそろえる。

## 範囲

- 前提: Developer の本物の中身と連絡先（`.ai/gaps.md` G-001）と Development の本物の一覧（G-008。範囲と契約は G-006・PS-134。外待ち。マスターが用意する）が `content/` に置かれていること（置くのはマスターの PS-204）。
  置かれていなければ、このチケットは始めず、置かれるのを待つ（ジョブは本物の中身を作らない・推測で埋めない）
- 変える（本物の中身を置く前の文書の整え。この変更で済ませる）: ADR 0019 を ADR 0021 で置き換える（ADR の README・`.ai/architecture.md` の `content/` の行・`.ai/allocation.md` REQ-153・`.ai/tests/test-plan.md` TC-006・TC-091 の文・`tests/test_tc091_static_site_tech.py`・`.ai/requirements.md` FR-005・`.ai/db.md` の git の履歴の扱い・`.ai/INDEX.md`・G-109）。チケット PS-204・PS-205 を切る
- 変える: 作業のディレクトリの直下の `.secretary-moves.json` の `build`・`shoot`（生成した 6 ページを、PC の幅 1280px とスマートフォンの幅 390px で撮る。REQ-146・FR-054。
  `to` は `.ai/design/shots/` の下）
- 変える: `.ai/design/compare.md` の M2 の観点の表の「見る画面」の列（撮った PNG のパス）
- 変えない: 判定の列（`未` のまま。マスターが PS-180 で書く）・`.ai/mvp.md`・`.ai/status.md`・`standards/`・`scripts/check.sh` の命令・既存の 12 枚

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本）

## 受け入れ確認

- [ ] ADR 0021 が `採用` で、ADR 0019 が `置き換え（→ 0021）`、FR-005・TC-006・TC-091・REQ-153・`content/` の記述が ADR 0021 とそろっている
- [ ] 本物の中身で生成したページのスクリーンショット（6 ページを幅 1280px と 390px で撮ったもの。REQ-146）が `.ai/design/shots/` に実在する
- [ ] 観点の表の「見る画面」の列が、その PNG を指す（TC-082 が通る）
- [ ] 判定の列がすべて `未` のままで、ジョブが判定を書いていない
- [ ] `sh scripts/check.sh` が通る
