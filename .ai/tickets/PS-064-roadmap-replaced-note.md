# PS-064 roadmap.md の「〜で置き換え」の注記を今の状態の書き方にする
状態: done
M: M1
種類: 持ち越しの整理

## 目的

設計の点検（check:consolidation）で `.ai/roadmap.md` に「〜で置き換え」の注記が 1 行残っていた。
文書は今の状態だけを書く決まりのため、その行を、今生きている決定（ADR 0006・0007）だけを指す書き方に直す。
経緯は ADR と git に任せる。

## 範囲

- `.ai/roadmap.md` の 4. の表の PS-017 の行 1 行だけを直す。M ごとの FR の行（`- M1: FR-…`）と M1 の FR の一覧は変えない。
- 置き換えの先は `.ai/adr/` の各 ADR の状態の行で確かめた（0003 → 0006、0004 → 0007。0006・0007 は `採用`）。
- ほかの文書にこの行と食い違うものはない。`.ai/mvp.md`・`.ai/design/mock/` は変えない（直しは要らない）。
- PS-063 が触る受け取りの図と `.ai/requirements.md` の出どころの部分には触れない。
- `.ai/INDEX.md` にこのチケットの行を足す。

## 依存

なし

## 受け入れ確認

- `.ai/roadmap.md` に「で置き換え」の文字列がない。
- `.ai/roadmap.md` の直した行が指す ADR 0006・0007 の状態の行が `採用` である。
- `.ai/roadmap.md` の `- M1:` の行が変更の前と同じ。
- `.ai/INDEX.md` に `.ai/tickets/PS-064-roadmap-replaced-note.md` の行がある。
- `sh scripts/check.sh` が通る。
