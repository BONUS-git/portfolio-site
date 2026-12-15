# PS-053 R-017 roadmap の FR の形と要求仕様の段階
状態: done
M: M1
種類: 指摘の対応

## 目的

目標の受け入れ条件 9（チケットのない重大・中の指摘を 0 件にする）。チケットのない中の指摘 R-017
（`.ai/reviews/0003-phase-evaluation-2026-12-13.md`「### R-017 — roadmap の FR の形と、要求仕様を書かない段階が合わない」。
区別は中）に対応する。

指摘の中身: 固定コードが読む roadmap の M の行の形は `- M1: FR-001…` だが、指摘のときは要求仕様（`.ai/requirements.md`）が
まだなく、図は「requirements.md はまだないので F を書く」としていた。チケットを切るジョブが、FR を先に作るか F で書くかを
推測で決めることになる。根拠の箇所は `.ai/triage.md` K-006・`.ai/diagrams/usecase-site.md` と
`.ai/diagrams/component-site.md` の `- FR:` の行・`.ai/README.md`。直し方の案は、roadmap の M の行の ID の形（F-NN か FR-NNN か）
を決め、固定コードの読み方に合わせること。

根拠の箇所を今の文書で確かめた結果、後の変更ですでに直っている（対応は (b)）。`.ai/requirements.md` が FR-NNN と F との対応を
持ち、PS-026（done）で `.ai/roadmap.md`「1. M の一覧」の M の行を FR-NNN で書いた。`.ai/gaps.md` G-028 は理由が
「残りはない（PS-026）」で、出どころに R-017 がある。図 2 つの `- FR:` の行も FR-NNN で書かれている。新しい OQ・gaps の行・
ADR は足さない。

## 範囲

- 変える: このチケット・`.ai/INDEX.md`（「チケット」の表に PS-053 の行）・`.ai/roadmap.md` 4. の表（PS-053 の行。4. の前書きの
  決まりのとおり）
- 変えない: `.ai/mvp.md`・`.ai/design/`・`.ai/status.md`・`.ai/triage.md`・`.ai/open-questions.md`・`.ai/gaps.md`・`.ai/adr/`・
  `.ai/requirements.md`・`.ai/diagrams/`・ほかのチケット（PS-020〜PS-049 の open のチケットを含む）

## 依存

- 前に要るもの: なし

## 受け入れ確認

- [x] `.ai/requirements.md` に、節「## 1. 機能要件（FR）」と「## 3. F と FR の対応」がある
- [x] `.ai/roadmap.md`「1. M の一覧」の M の行が `- M1: FR-001〜FR-033, FR-035〜FR-039` と `- M2: FR-034, FR-040` で、F-NN だけで
  書いた M の行がない
- [x] `.ai/gaps.md` G-028 の理由の列に「残りはない（PS-026）」があり、出どころの列に R-017 がある
- [x] `.ai/tickets/PS-026-roadmap-m-rows-by-fr.md` の状態が done である
- [x] `.ai/diagrams/usecase-site.md` と `.ai/diagrams/component-site.md` の `- FR:` の行が FR-NNN で書かれ、`.ai/requirements.md`
  「3. F と FR の対応」を指している
- [x] 「requirements.md はまだない」「F を書く」が、`.ai/diagrams/`・`.ai/README.md`・`.ai/INDEX.md`・`.ai/roadmap.md` に 0 件である
- [x] `.ai/README.md` の表に `requirements.md` の行がある
- [x] `.ai/INDEX.md` の「チケット」の表と、`.ai/roadmap.md` 4. の表に PS-053 の行がある
- [x] `.ai/mvp.md`・`.ai/design/`・`.ai/status.md`・`.ai/triage.md` が変わっていない
- [x] 変えたファイルに、ホームを指す絶対パスが 0 件である
- [x] `sh scripts/check.sh` が通る
