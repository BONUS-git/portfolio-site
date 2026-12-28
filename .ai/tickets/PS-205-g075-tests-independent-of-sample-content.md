# PS-205 G-075 架空のサンプルの中身を前提にするテストを、本物の中身でも通る確かめにする
状態: done
M: M2
種類: 実装
担当: ジョブ
親: PS-162
依存: なし

## 目的

マスターが本物の中身を `content/` に置く（PS-204）と、`content/` の架空のサンプルを前提にしているテストが落ちて、`sh scripts/check.sh` が通らなくなる。本物の中身に入れ替えても通るよう、そのテストを、固定の fixture か中身によらない確かめに変える。

## 範囲

- 変える: `tests/test_tc031_developer_page.py`（本物の `content/developer.json` の表示名「Developer A」・アバターの「A」・連絡先 `https://example.invalid/contact` を値で確かめている部分。値を持つ fixture を `tests/fixtures/` に置いてそれで確かめるか、本物の中身から導いた値で確かめる。https のリンクだけで、mailto・tel・メールアドレスがない確かめは本物の中身にも当てる）
- 変える: `tests/test_tc006_fictitious.py`（本物の `content/` に当てている「URL が example.invalid だけ」「プロジェクト名が `プロジェクト [A-Z]` の形」を、fixture に当てる。本物の中身には、連絡先・個人を示す欄がない確かめ・私生活や金額の語がない確かめ・URL の欄がない確かめを当て続ける）
- 変える: `tests/test_tc068_developer_contacts.py`（本物の `content/developer.json` の連絡先がちょうど 1 件であることを求めている部分は、1 件以上で確かめる形にする）
- 変える: `tests/test_tc024_development.py`（本物の `content/development.json` に求めている「開発中」の札（`state-wip`）・履歴の `tl-done` と `tl-issue` の両方・履歴のファイルの順が日付の新しい順でないこと（`assertNotEqual`）を、`make_data` などの fixture で確かめる形にする。本物の中身には、検証・ビルド・`dist` の確かめが通ることと、書かれた項目が描かれることだけを当てる）
- 変える: 文書。`.ai/tests/test-plan.md` の TC-006・TC-031・TC-024・TC-068 の文を「架空の値は fixture で確かめ、本物の `content/` には形の確かめだけを当てる」向きに書き直す。`.ai/requirements.md` の FR-005 も同じ向きに書き直し、`.ai/architecture.md` の `content/` の行・`.ai/api.md` の FR-005 の行・`.ai/db.md` から「移すのは PS-205」などの途中の言い方を消す。ほかの文書（`.ai/INDEX.md` など）に同じ記述があれば同じ変更でそろえる
- そのほか、本物の `content/` の値・件数・並びの形（固定の件数・添字・架空の文字列）に頼るテストがあれば、同じ向きで直す。探すのは文字列だけにせず、`CONTENT` を読むテスト（`load(CONTENT / ...)`・`run_verify(CONTENT)`）を全部見て、件数の固定（`len(...) == N`）・添字の固定・値の一致を確かめる
- 変えない: `content/`（本物の中身を置くのはマスターの PS-204）・`scripts/check.sh` の命令・`.ai/status.md`・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本）

## 受け入れ確認

- [x] `tests/` の `content/` を読むテストが、「Developer A」「プロジェクト A」「（架空）」と `example.invalid` の連絡先の値を、本物の `content/` に求めていない（fixture で確かめる）
- [x] 本物の `content/` に対する確かめ（連絡先に mailto・tel・メールアドレスがない・私生活や金額・絶対パスの語がない・URL の欄がない）は残っている
- [x] 試しに `content/developer.json` と `content/development.json` を別の中身（`Developer A` でない名前・`プロジェクト A` でない一覧）（連絡先 2 件・課題の履歴なし・日付順の一覧）にしても、`sh scripts/check.sh` 全体が通る（実施済み: 試し 1 は `developer.json` を表示名 `Handle Z`・https の偽の連絡先 2 件、`development.json` を偽のプロジェクト 2 件（開発中と完了）・課題なしの日付順の履歴・次の予定 1 件にし、試し 2 は `projects`・`history`・`next` を空にした。どちらも `sh scripts/check.sh` が `check: ok`（645 件）。試しのあと `content/` は元の中身に戻した）
- [x] `CONTENT` を読むテスト全体で、本物の `content/` の件数・添字・値の形・札の種類・履歴の種類・並びの順（例: 連絡先がちょうど 1 件・`state-wip`・`tl-issue`・日付順でない並び）を固定で求めるものがない（TC-068・TC-024 を含む）
- [x] TC-006・TC-031・TC-024・TC-068 の文と FR-005 が、fixture で架空の値を確かめ、本物の `content/` には形の確かめだけを当てる向きに直っている
- [x] `sh scripts/check.sh` が通る
