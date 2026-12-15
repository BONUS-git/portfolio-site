# PS-041 R-025 開発・検証環境の構築計画を environment.md に書く
状態: done
M: M1
種類: 指摘の対応

## 目的

目標の条件 10 を満たし、段階の評価の重大な指摘（R-025）を直す。`.ai/reviews/0006-phase-evaluation-2026-12-15.md` R-025
（評価の ID E-022）: 設計（詳細）の達成の条件の `.ai/environment.md`（スタックの計画・IaC の設計・最後の節
「## マスターが用意するもの」の 5 列の表）がない。設計の段階の `.ai/` の文書だけのチケットなので、同じ変更で実装して done にする。

## 範囲

- 足す: `.ai/environment.md`（1. 前提・2. スタック・3. ローカルでの生成と検証・4. CI の計画・5. IaC の設計・最後の節
  `## マスターが用意するもの`）。スタックは ADR 0005・0004 と `.ai/architecture.md` 3. にそろえる
- 足す: 子チケット `.ai/tickets/PS-042-check-environment-master-tools.md`（最後の節の表を `scripts/check.sh` で確かめる点検。
  コードの変更なので、この変更では切るだけ）
- 足す: `.ai/gaps.md` G-042（IaC の細部と道具の選定。向かう M: M2）
- 変える: `.ai/INDEX.md`（「設計」の節に `.ai/environment.md` の行、「チケット」の節に PS-041・PS-042 の行）
- 変える: `.ai/roadmap.md`（3. M2 の範囲に G-042、4. の表に PS-041・PS-042 の行）
- 変える: `.ai/architecture.md`（1. 前提に `.ai/environment.md`、4. あとで決めるものに G-042）
- 読んで食い違いがないことを確かめ、変えない: `.ai/security.md`（4. 秘密の値・6. の S-01〜S-16 は environment.md の記述と合う）
- 変える: PS-038・PS-039（範囲と受け入れ確認を、受け持ちが PS-041・PS-042 にあると指す形にして `状態: done`）と、
  `.ai/INDEX.md` のその 2 行の状態
- 変えない: `.ai/mvp.md`・`.ai/brief.md`・`.ai/status.md`・自動の実行の定義・`scripts/check.sh`。
  デプロイ・外部のサービスやアカウントの利用・費用のかかる操作はしない

## 依存

- 前に要るもの: なし（環境の計画を受け持つ既存のチケットどうしが互いを前に要るとしていて進められないため、このチケットが
  単独で受け持つ）

## 受け入れ確認

- [x] `.ai/environment.md` があり、最後の見出しが `## マスターが用意するもの` で、その表が
  `` | 道具 | 主版 | 場所（ジョブ か CI） | 確かめ方（`<道具> --version`） | 待つチケット | `` の 5 列の見出しを持つ
- [x] 表の確かめ方の列がどの行も `--version` を含む
- [x] `.ai/environment.md` の IaC の節（5. IaC の設計）に「適用しない」と書かれている
- [x] `.ai/INDEX.md` に `.ai/environment.md` の行がある
- [x] `.ai/tickets/PS-042-check-environment-master-tools.md` があり、`状態: open` である
- [x] `sh scripts/check.sh` が通る

## 備考（秘書への問い）

- PS-038・PS-039 は、受け持ちを PS-041・PS-042 に移して `状態: done` にした。中身のない受け持ちの移しを `done` と
  するか、別の閉じ方（閉じ印を集めるなど）にするかは秘書に任せる
- 「目標の条件 10」はマスターの指示の言葉のまま書いた
- `.ai/roadmap.md` 4. の表に PS-037〜PS-040 の行がないこと（R-028）は仕分けの持ち越しなので、この変更では足していない
