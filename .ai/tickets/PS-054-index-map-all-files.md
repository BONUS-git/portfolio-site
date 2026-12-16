# PS-054 地図 .ai/INDEX.md に .ai/ のすべての文書と図を載せ、切れたリンクを直す
状態: done
M: M1
種類: 地図と図

## 目的

受け入れ条件 7 を満たし、地図 `.ai/INDEX.md` の切れと漏れを 0 件にする。直近の変更で足したファイル（PS-050〜PS-053 の
チケット・`.ai/diagrams/sequence-m1-build-view.md`・`.ai/diagrams/sequence-m1-update-receive.md`・
`.ai/reviews/0006-phase-evaluation-2026-12-15.md`〜`.ai/reviews/0008-phase-evaluation-2026-12-15.md`）が漏れている恐れがあった。

develop（5d91754）で調べた結果:

- 漏れ: `.ai/` 配下のファイル（モック `.ai/design/mock/` の各ファイルと画像を含む）は、まだないこのチケットのほかは、
  どれも地図にバッククォートで出ていた。漏れは 1 件（このチケット）
- 切れ: 地図に Markdown のリンクはない。バッククォートのパスのうち、レポジトリにないものは「図」の表の
  `.ai/diagrams/sequence-m1-update-receive.md` の行の公開用データの置き場のディレクトリ名 1 件。地図の「足し方」の決まり
  （バッククォートで名指すのはレポジトリにあるパスだけ）に反するので、バッククォートを外した言葉に書き換える（意味は変えない）
- `.ai/triage.md` の最新の回（仕分け 6）に、地図にかかわる「今決める」（K-NNN）はない

## 範囲

- 変える: このチケット・`.ai/INDEX.md`（「チケット」の表に PS-054 の行・「図」の表の上の 1 か所の書き換え）
- 変えない: `.ai/mvp.md`・`.ai/design/`（モックと `.ai/design/notes.md`）・`.ai/roadmap.md`・`.ai/status.md`・ほかのすべての
  `.ai/` のファイル

## 依存

- 前に要るもの: なし

## 受け入れ確認

- [x] `.ai/` 配下の各ファイルのパス（PS-054 自身を含む）が `.ai/INDEX.md` にバッククォートで 1 回以上出ている
- [x] `.ai/INDEX.md` のリンクとパスが指すファイルが、どれも develop にある（`--version`・`[assumed]`・`open`・`done`・`状態:`
  のようなパスでない語は除く）
- [x] `.ai/INDEX.md` とこのチケットのほかに差分がない
- [x] `sh scripts/check.sh` が通る
