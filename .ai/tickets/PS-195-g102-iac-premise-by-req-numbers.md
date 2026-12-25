# PS-195 G-102 IaC の前提の食い違いの参照を要件の番号で書き直す
状態: open
M: M2
種類: 文書の更新
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-102（要件の漏れ REQ-195・REQ-208）。`.ai/allocation.md` の REQ-195・REQ-208 の仕様と前提は「IaC のファイルは
このレポジトリに作らない」と書き、ADR 0015 は配信の設定の宣言のファイルを `infra/` に置く（置き場の説明と点検 S-25 は PS-172 で
済み。宣言のファイルは G-093）。G-102 の理由と ADR 0015 の影響の節は、この前提を `PRE-048・PRE-088` の番号で指すが、
今の `.ai/allocation.md` では PRE-048 は REQ-199 の前提で、PRE-088 はない。PRE の番号は見直しで変わるので、要件の番号
（REQ-195・REQ-208。PRE-048 の指していた前提は REQ-199）で指す形に直し、G-102 の理由を今の状態（済んだこと・残ること）に
書き直す。`.ai/allocation.md` は秘書の文書なので直さず、前提の見直しは秘書に頼んだまま残す。

## 範囲

- 変える: `.ai/gaps.md` G-102 の理由と出どころ、`.ai/adr/0015-iac-declarations-in-infra-dir.md` の「影響」の節の PRE の番号の参照（決定の中身と状態の行は変えない）
- 変えない: `.ai/allocation.md`・`.ai/mvp.md`（中身も参照も）・`.ai/status.md`・`.ai/environment.md`・`.ai/architecture.md`・`.ai/deploy/readiness.md`・`infra/`・`scripts/check.sh`・`standards/`。新しい FR・TC は作らない。REQ-195・REQ-208 の受け入れ条件は変えない

## 受け入れ確認

- [ ] `.ai/gaps.md` G-102 の理由と出どころに PRE の番号がなく、前提を REQ-195・REQ-208（と REQ-199）の番号で指している
- [ ] G-102 の理由が今の状態に書き直してある（済んだこと: `infra/` の置き場の説明と点検 S-25 は PS-172、宣言のファイルは G-093。残ること: `.ai/allocation.md` の前提の見直しを秘書に頼む）
- [ ] ADR 0015 の「影響」の節に `PRE-048`・`PRE-088` がなく、要件の番号で指している。状態の行は `採用` のまま
- [ ] `.ai/environment.md` 5.・`.ai/architecture.md`・`.ai/deploy/readiness.md` に、M2 で `infra/` に宣言のファイルを置く ADR 0015 と食い違う記述がない
- [ ] `sh scripts/check.sh` が通る
