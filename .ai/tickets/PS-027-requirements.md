# PS-027 PS-026 の前提 requirements.md に FR と NFR を定義する
状態: done
M: M1
種類: 設計の文書

## 目的

PS-026（`.ai/gaps.md` G-028）は `.ai/requirements.md` の FR-NNN の番号づけを依存にするが、その文書はまだない。確かめ済みの
`.ai/mvp.md` の F（F-01〜F-13）・`.ai/brief.md`・`.ai/brief-map.md`・ADR 0001〜0005 を元に、機能要件（FR-NNN）と
非機能要件（NFR-NNN）を定義し、PS-026 が F から FR を引けるようにする。設計の段階の `.ai/` の文書だけのチケットなので、
同じ変更で切って done にする。

## 範囲

- 作る: `.ai/requirements.md`（1. 機能要件 FR-001〜FR-040・2. 非機能要件 NFR-001〜NFR-015・3. F と FR の対応・4. 要件にしないもの）。
  各 FR に元の F の番号と区別の印、各 NFR に区別の印を書く。M の割り当ては書かない（PS-026 で roadmap に書く）
- 変える: 地図 `.ai/INDEX.md`（「構想と MVP」に `.ai/requirements.md` の行、「チケット」に PS-027 の行を足す。ほかの行は変えない）
- 変える: 図 `.ai/diagrams/usecase-site.md`・`.ai/diagrams/component-site.md` の `- FR:` の行の括弧の中（「requirements.md は
  まだない」を、F と FR の対応の節を指す記述にする）。F の番号は変えない（番号を FR にそろえるのは PS-026）
- 変えない: `.ai/mvp.md`・`.ai/roadmap.md`・モック・`.ai/design/notes.md`・ADR・`.ai/status.md`・`.ai/triage.md`
- 食い違い: 見つけたものは既にある gaps の行（G-011 の F-13 の費用の見込み・G-012 の C3 の置き場・G-017 の F-11 の比べ・
  G-028 の roadmap の M の行）にあり、新しい G-NNN の行は要らなかった

## 依存

なし

## 受け入れ確認

- [x] `.ai/requirements.md` に `FR-001` から始まる FR の定義の行があり、どの FR にも F 番号と [explicit]・[inferred]・[assumed] のどれかが書かれている
- [x] `.ai/requirements.md` に `NFR-001` から始まる NFR の定義がある
- [x] `.ai/INDEX.md` に `.ai/requirements.md` の行がある
- [x] `sh scripts/check.sh` が通る
- [x] 個人情報・実在の人や団体の名前を書いていない（例が要るときは架空の値を使う）

## 備考

- 秘書への問い: 指示は INDEX に 1 行足すことだったが、地図の「足し方」の決まり（チケットを足す変更で「チケット」の節に 1 行足す）に
  従い、PS-027 の行も足した。足した行の数を数える点検があれば知らせてほしい。
- 秘書への問い: 2 つの図の `- FR:` の行の括弧は、requirements.md ができると事実と食い違うので直した。F から FR-NNN への
  番号の書き換えは PS-026 に残した。
