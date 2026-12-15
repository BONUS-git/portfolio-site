# PS-038 開発・検証環境の構築計画を environment.md に書く
状態: done
M: M1
種類: 設計の文書

## 目的

目標の受け入れ条件 10（開発と検証の環境の構築計画を `.ai/environment.md` に書く）の受け持ちを、PS-041 と PS-042 に移す。
このチケットと PS-039 は互いを前に要るとしていて進められないため、中身は持たない。

## 範囲

- `.ai/environment.md`（スタックの計画・IaC の設計・最後の節 `## マスターが用意するもの` の 5 列の表）と、`.ai/INDEX.md`・
  `.ai/roadmap.md`・`.ai/architecture.md` のそろえ直しは PS-041 が受け持つ
- `scripts/check.sh` の表の点検と `tests/` のテストは PS-042 が受け持つ
- このチケットでは文書もコードも作らない

## 依存

- 前に要るもの: なし

## 受け入れ確認

- [x] `.ai/tickets/PS-041-environment-plan-r025.md` があり、`.ai/environment.md` の範囲を受け持つ
- [x] `.ai/tickets/PS-042-check-environment-master-tools.md` があり、`scripts/check.sh` の点検の範囲を受け持つ
