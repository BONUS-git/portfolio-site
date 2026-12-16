# PS-091 M1 の準備書 .ai/deploy/readiness.md を書く
状態: done
M: M1
種類: 設計の文書

## 目的

`.ai/README.md` の一覧にあるデプロイの準備書 `.ai/deploy/readiness.md` を作り、サーバーの側の 9 項目（クラウドのアカウントと
権限・リージョン・ドメインと DNS と TLS・秘密の値（名前だけ）・費用の見積もり・IaC・バックアップ・監視・戻し方）の状態と根拠を
1 枚にまとめる（F-13・`.ai/roadmap.md` M1-7・G-009）。デプロイはしない。実際の値は書かない。

## 範囲

- 作る: `.ai/deploy/readiness.md`
- 変える: `.ai/INDEX.md`（2 行だけ）・`.ai/roadmap.md`（2. M1-7 のジョブが作るもの・4. の PS-091 の行と PS-083 の前に要るもの）・
  `.ai/tickets/PS-083-m1-7-cost-estimate.md`（範囲の 2 行）・`.ai/gaps.md`（G-054）
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`scripts/check.sh`・CI の設定・PS-073・PS-090・費用の見込みの節（PS-083 の範囲）・デプロイ

## 依存

なし

## 受け入れ確認

- [x] `.ai/deploy/readiness.md` に `- 確かめた M: M1` の行がある
- [x] 表 `| 項目 | 種類 | 状態 | 根拠・メモ |` に、上の 9 項目の行がある
- [x] 状態の列がすべて、未確認・秘書が決めた・マスターの用意が要る・用意済み のどれかである
- [x] 「秘書が決めた」の行の根拠に、採用の ADR の番号がある
- [x] 費用の行の根拠に PS-083 と G-009 がある
- [x] 実際の値（アカウント ID・ドメイン・プロファイル名・パス）がない
- [x] `.ai/INDEX.md` に新しい 2 ファイルの行がある
- [x] `.ai/roadmap.md` 4. に PS-091 の行があり、PS-083 の前に要るものに PS-091 がある
- [x] PS-083 の範囲が readiness.md を「作る」と書いていない
- [x] 監視と戻し方の細部が `.ai/gaps.md` の G-054（M2）にある
- [x] `sh scripts/check.sh` が通る
