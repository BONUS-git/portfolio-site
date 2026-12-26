# PS-176 G-074 ポートフォリオ特化のページ構成と単独で共有できる導線を確かめる
状態: done
M: M2
種類: 実装
担当: ジョブ
親: PS-161
依存: なし

## 目的

REQ-004（FR-049）と REQ-015（FR-048）を、ビルドの結果の検査とテストで確かめる。ページは 6 つ、ナビゲーションは同じ 6 項目で、
Overview と Developer がそれぞれ固有のタイトルと OGP を持ち、1 回のクリックで行き来できる。

## 範囲

- 変える: `tools/build/` の検査（`dist`。ページの数・ナビゲーションの項目・フォームとスクリプトの要素・Overview と Developer の
  OGP とリンク。足りない点検だけ）・`templates/`（リンクが足りないときだけ）
- 変える: テスト `tests/test_tc076_portfolio_only_pages.py`・`tests/test_tc077_overview_developer_share.py`。TC は
  `.ai/tests/test-plan.md` の TC-076・TC-077
- 変える: `.ai/` の文書で食い違うもの
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`.ai/allocation.md`・`standards/`・`scripts/check.sh` の命令

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [x] TC-076（REQ-004）のテストが通り、`sh scripts/check.sh` から動く
- [x] TC-077（REQ-015）のテストが通り、`sh scripts/check.sh` から動く
- [x] 失敗の出力にページの中身を出さない
- [x] `sh scripts/check.sh` が通る
