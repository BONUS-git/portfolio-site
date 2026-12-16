# PS-050 M1 の範囲の図を描き、図の「確かめた M」をそろえる
状態: done
M: M1
種類: 地図と図

## 目的

受け入れ条件 5「M1 の範囲の図」を満たす。`.ai/diagrams/` にはユースケース図とコンポーネント図しかなく、M1 の主な流れ
（`.ai/roadmap.md` 1. の `- M1: FR-001〜FR-033, FR-035〜FR-039`・`.ai/architecture.md` 2.2・`.ai/async.md` 3.1〜3.3）の
シーケンス図がない。M1 の範囲の図を 1 図 1 ファイルで足し、M1 の FR にかかわる図のすべての `- FR:`・`- ADR:`・
`- 確かめた M:` の行を今の文書にそろえる。設計の段階の `.ai/` の文書だけのチケットなので、切る変更でそのまま実装する。

## 範囲

- 作る: `.ai/diagrams/sequence-m1-build-view.md`（ビルドと閲覧。M1-2〜M1-5・M1-7）
- 作る: `.ai/diagrams/sequence-m1-update-receive.md`（更新の受け取り。M1-6 の F-10 の受け取り側）
- 作らない: 状態遷移図 `[assumed]`。理由: `.ai/async.md` 2. の共通の決めで、どの処理も途中の状態・キュー・ロック・再開を
  持たず、結果はコミットと環境変数で決まり、終了の値（0・1・2）で返るだけ。状態を持つもの（作業の枝 → 取り込みの依頼 →
  主の枝の承認）は FR-040・M2（G-022）で、M1 の外
- 作らない: ER 図 `[assumed]`。理由: `.ai/db.md` 2. で DB サーバーと CMS を持たず、データは種類ごとのファイル。
  セクションをまたぐ参照は、`overview.json` の `metric_highlights` から `metrics.json` の `id` への 1 つだけ（一方向）で、
  公開前検証が切れた参照を断る。ほかの参照は、同じセクションの中の `content/text/*.md` へのパスだけ。
  関係が 1 つなので図にせず、`.ai/db.md` 2. の文で持つ
- 変える: `.ai/diagrams/usecase-site.md` と `.ai/diagrams/component-site.md` の `- FR:` の行を F-NN の形から FR-NNN の形
  （`.ai/roadmap.md` 1. の M の行の形）に直す。`- ADR:` の行（0005・0003・0004・0001。すべて採用）と `- 確かめた M: M1` の行は
  今の文書と食い違わないので変えない
- 変える: `.ai/INDEX.md`（「図」の表に 2 行・既存の 2 行の説明の FR の範囲・「チケット」の表に PS-050 の行）
- 変える: `.ai/roadmap.md` 4. の表に PS-050 の行を足す（4. の前書きの決まりのとおり）
- 変える: `.ai/async.md` の前書きの図の参照に 2 つのシーケンス図を足す
- 使わない: ADR 0002（`置き換え（→ 0005）`）
- 変えない: `.ai/mvp.md`・`.ai/design/mock/`・`.ai/design/notes.md`・`.ai/status.md`

## 依存

- 前に要るもの: なし

## 受け入れ確認

- [x] `.ai/diagrams/sequence-m1-build-view.md` と `.ai/diagrams/sequence-m1-update-receive.md` のそれぞれに `- FR:`・`- ADR:`・
  `- 確かめた M: M1` の行と ```` ```mermaid ```` のブロック（`sequenceDiagram`）がある
- [x] M1 の FR にかかわる `.ai/diagrams/` の 4 図（`usecase-site.md`・`component-site.md`・`sequence-m1-build-view.md`・
  `sequence-m1-update-receive.md`）のすべてに `- 確かめた M: M1` の行がある
- [x] 4 図の `- FR:` の行が FR-NNN の形で、M1 の行（FR-001〜FR-033, FR-035〜FR-039）の中の FR を書き、M2 の FR は M2 の印を付けている
- [x] どの図の `- ADR:` の行にも 0002 がない
- [x] `.ai/INDEX.md` の「図」の表に `.ai/diagrams/sequence-m1-build-view.md` と `.ai/diagrams/sequence-m1-update-receive.md` の行がある
- [x] `.ai/roadmap.md` 4. の表に PS-050 の行がある
- [x] `.ai/mvp.md`・`.ai/design/mock/`・`.ai/design/notes.md`・`.ai/status.md` が変わっていない
- [x] 変えたファイルにホームを指す絶対パスが 0 件
- [x] `sh scripts/check.sh` が通る
