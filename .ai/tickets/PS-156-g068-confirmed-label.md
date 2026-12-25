# PS-156 G-068 マスター確認済みの札と導入の文を決める
状態: done
M: M2
種類: 設計の文書
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-068。更新履歴の「マスター確認済み」の札と導入の文を出すかと、確認の有無の欄を `updates.json` に足すかを決める
（OQ-005 の決定: すべての更新をマスターが取り込みの承認で確かめる）。欄は足さない `[assumed]`（取り込みの承認は主の枝の保護で守る。FR-040）。
札と導入の文は `.ai/design/` の方針（criteria）に照らして決め、方針から決まらない見た目の選択は 1 つに決め打ちせず、案を並べて
`.ai/open-questions.md` に `要回答`（`- 止める M: M2`）を立てる。外部の製品名は書かず役割の名前で書く。

## 範囲

- 変える: `.ai/design/notes.md`・`.ai/design/compare.md`（方針の項目と案）・`docs/bonus-update.md`（欄を足さない決定）
- 変える: `.ai/open-questions.md`（方針で決まらないときだけ。案・暫定・`- 止める M: M2`）
- 変える: `.ai/gaps.md` G-068 の理由の受け持ちを PS-156 にする
- 変える: `.ai/roadmap.md` 4. の表にこのチケットの行を足す
- 変えない: `schema/updates.schema.json`・`content/updates.json`（欄を足さないため）・`.ai/mvp.md`・`.ai/status.md`・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [x] 確認の有無の欄を `updates.json` に足さない決定が `docs/bonus-update.md` に書かれ、`schema/updates.schema.json` と食い違わない
- [x] 札と導入の文が、方針で決めた形か、案を並べた `要回答`（`- 止める M: M2` の行つき）のどちらかで書かれている
- [x] `.ai/gaps.md` G-068 の理由の頭に `残りはない（PS-156）` がある
- [x] `.ai/roadmap.md` 4. にこのチケットの行がある
- [x] `sh scripts/check.sh` が通る
