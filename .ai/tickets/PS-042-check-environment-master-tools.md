# PS-042 environment.md のマスターが用意するものの表を check.sh で確かめる
状態: done
M: M1
種類: 基盤構築

## 目的

`.ai/environment.md` の最後の節 `## マスターが用意するもの` の表は、秘書が読んでマスターに道具の用意を頼む入力（DLG-20）。
表の形が崩れると秘書が読めないので、形を `scripts/check.sh` の固定の点検で確かめる。親は PS-041。
`.ai/reviews/0006-phase-evaluation-2026-12-15.md` R-025（E-022）の担当のうち、`scripts/check.sh` の表の点検を受け持つ
（PS-039 から移したもの）。

## 範囲

- 変える: `scripts/check.sh` に環境の計画の表の点検（S-17）を足す。確かめること:
  1. `.ai/environment.md` がある
  2. 最後の `## ` の見出し（コードのブロックの中は数えない）が `## マスターが用意するもの` である
  3. その節に表があり、表の見出しの行が `` | 道具 | 主版 | 場所（ジョブ か CI） | 確かめ方（`<道具> --version`） | 待つチケット | `` と一致し、区切りの行が 5 列
  4. データの行が 1 行以上あり、どれも 5 列
  5. 場所の列が `ジョブ` か `CI`
  6. 確かめ方の列が `` `<道具> --version` ``（道具の列の名前と同じ）
  7. 待つチケットの列が `PS-NNN` の形か空
- 失敗のときはファイル名と項目（と行の番号）だけを出し、表の中身は出さない
- 足す: `tests/check-environment.test.sh`（S-18）と偽のファイル `tests/fixtures/environment.*.md`。一時のレポジトリで、
  通る例と落ちる例（列が足りない・節が最後でない・場所の値が違う・見出しの行が違う・データの行がない・`--version` でない・
  待つチケットの形が違う・ファイルがない）を確かめる。落ちる例は、その例の項目の文言で落ちたことも求める。利用者の git の設定に
  頼らない（`GIT_CONFIG_GLOBAL=/dev/null`・`GIT_CONFIG_NOSYSTEM=1`・一時の `HOME`）。既存の `CHECK_SELFTEST` の形で
  `scripts/check.sh` から動かす
- 変える: `tests/check-deny-list.test.sh` の一時のレポジトリに通る形の `.ai/environment.md` を置く（S-17 がそこでも動くため）
- 変える: `.ai/environment.md` の表を点検の形にする（道具と場所ごとに 1 行。待つチケットは、まだ切っていない M1-2 の最初の
  実装のチケットを指せないので空にし、G-025 を表の下に書く）
- 変える: `.ai/security.md` 6. の固定の点検の表に S-17・S-18 の行を足し、点検の番号の範囲をそろえる
- 変える: `.ai/INDEX.md` に「確かめの台本とテスト」の節と新しいファイルの行を足し、PS-042 の状態を今の状態にする。
  `.ai/README.md` の environment.md の行に S-17 を書く
- 変えない: `.ai/mvp.md`・`.ai/roadmap.md`（マスターの指示。roadmap.md 4. の PS-042 の状態のずれは `.ai/gaps.md` G-043）・
  `.ai/brief.md`・`.ai/status.md`・自動の実行の定義

## 依存

- `.ai/roadmap.md` 4. の表の PS-042 の行の前に要るものが done

## 受け入れ確認

- [x] 範囲の 1〜7 を確かめる点検（S-17）が `scripts/check.sh` にある
- [x] `tests/check-environment.test.sh` が通る例で成功し、落ちる例（列が足りない・節が最後でない・場所の値が違う ほか）で
      それぞれ失敗することを確かめ、`scripts/check.sh` から動く。偽のファイルは `tests/fixtures/` にあり、利用者の git の設定に頼らない
- [x] `.ai/security.md` 6. の表に S-17・S-18 の行がある
- [x] `.ai/INDEX.md` に新しいファイルの行がある
- [x] `.ai/environment.md`・`.ai/security.md` と点検の記述が食い違わない
- [x] `sh scripts/check.sh` が通る
