# PS-006 R-013 K-001 地図 .ai/INDEX.md をほかの K より先に作る
状態: done
M: M1
種類: 指摘の対応

## 目的

仕分け 1（`.ai/triage.md`・2026-12-11）の「今決める」の K-001（地図 `.ai/INDEX.md`）を、評価の指摘への対応より先に、
次の変更で作る。同じ変更で残りの K（K-002〜K-005）のチケットを切り、1 回に 1 つずつ取る順を依存で決める
（秘書の段階の評価 `.ai/reviews/0002-phase-evaluation-2026-12-12.md` の R-013・E-013）。

## 範囲

- 作る: 地図 `.ai/INDEX.md`。「知りたいこと → 図 → 文書の節」の形の表で、今ある文書を名指す
  - `.ai/mvp.md`（MVP の定義・F-01〜F-13）
  - `.ai/open-questions.md`（マスターに聞くこと）
  - `.ai/design/notes.md` と `.ai/design/mock/ac-timeline/`（画面のデザインとモック）
  - `.ai/adr/`（決めたこと）
  - `.ai/gaps.md`（持ち越し）・`.ai/triage.md`（仕分け）
  - `.ai/reviews/`（秘書の段階の評価）・`.ai/tickets/`（チケット）
  - `.ai/status.md`（進捗。秘書が書く）
  - 図（`.ai/diagrams/`）と `.ai/brief-map.md` はまだないので、図の列は「なし（K-003 で作る）」と書き、
    作った変更で地図に載せる
- 作る（同じ変更で）: 残りの K のチケットを 1 つの K に 1 枚ずつ（K-002・K-003・K-004・K-005 の計 4 枚）、`状態: open`・
  `M: M1` で。番号は `.ai/tickets/` の続き番号。題に対応する K-NNN を 1 つ入れる。各チケットの目的・範囲・受け入れ確認は
  `.ai/triage.md` 仕分け 1 の各 K の理由の列に沿って書く（K-002 = PS-010・K-004 = PS-011・K-005 = PS-012・K-003 = PS-013）
  - K-002: `.ai/brief-map.md`（ブリーフの見出しを `.ai/mvp.md` の F か「入れない」と理由に対応させる。`mvp.md` は変えない）
  - K-004: 端末と部品の構成と主な技術の ADR
  - K-005: 更新の方式（Git へのコミットか、限定した公開用 API か）の ADR
  - K-003: `.ai/diagrams/` のユースケース図とコンポーネント図（別々の Mermaid の図）
- 順: 各チケットの「依存」の節で、K-001（このチケット）→ K-002 → K-004 → K-005 → K-003 の順にする
  - K-002 はこのチケット（PS-006）に依存する
  - K-004 は K-002 のチケットと PS-004 に依存する（PS-004 の拒否の一覧の ADR は、K-004 が前提にする。PS-004 を K-004 の
    直前に取る）
  - K-005 は K-004 のチケットと PS-005 に依存する（PS-005 の M1 の完了の条件の ADR は、F-10 の外待ちの扱いを決め、K-005 が
    F-10 の作りを決める前提になる。PS-005 を K-005 の直前に取る）
  - K-003 は K-005 のチケットに依存する
- 変えない: `.ai/tickets/PS-004-deny-list-outside-repo.md`・`.ai/tickets/PS-005-m1-done-and-external-waits.md`（依存は「なし」の
  まま。順は K のチケットの依存の側で決める）・`.ai/gaps.md`・`.ai/mvp.md`
- 変える: `.ai/triage.md` 仕分け 1 の K-001 の行だけ（理由の列に済みの印と `残りはない` を書く。仕分けの列とほかの行は変えない）

## 依存

なし（次の変更でこのチケットを取る）

## 受け入れ確認

- [x] `.ai/INDEX.md` があり、`.ai/mvp.md`・`.ai/open-questions.md`・`.ai/design/notes.md`・`.ai/design/mock/ac-timeline/`・`.ai/adr/`・`.ai/gaps.md`・`.ai/triage.md`・`.ai/reviews/`・`.ai/tickets/`・`.ai/status.md` のそれぞれが名指されている
- [x] `.ai/INDEX.md` の地図が名指すパスが、どれもレポジトリにある
- [x] `.ai/INDEX.md` に、図と `.ai/brief-map.md` がまだないこと（K-003・K-002 で作る）が書かれている
- [x] `.ai/tickets/` に、K-002・K-003・K-004・K-005 のそれぞれを題に 1 つだけ含むチケットが 1 枚ずつあり、どれも `状態: open`・`M: M1` である
- [x] K-002 のチケットの依存に PS-006、K-004 に K-002 のチケットと PS-004、K-005 に K-004 のチケットと PS-005、K-003 に K-005 のチケットが書かれている
- [x] `.ai/triage.md` 仕分け 1 の K-001 の行の理由の列に、済みの印と `残りはない` が書かれ、ほかの行が変わっていない
- [x] この変更で `.ai/tickets/PS-004-deny-list-outside-repo.md`・`.ai/tickets/PS-005-m1-done-and-external-waits.md`・`.ai/mvp.md` が変わっていない
- [x] 変えたファイルに、利用者のホームを指す絶対パスが含まれない（`grep -e '/Use''rs/' -e '/ho''me/'` が 0 件）
- [x] `sh scripts/check.sh` が通る
