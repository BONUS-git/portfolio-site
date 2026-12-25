# PS-097 G-059 比べのスクリーンショット 12 枚の確かめを check.sh に入れる
状態: done
M: M1
種類: 実装
担当: ジョブ
親: なし
依存: PS-081, PS-095, PS-096, PS-098

## 目的

`.ai/gaps.md` G-059 の中身。ジョブはスクリーンショットを撮れないので、このチケットのジョブが `.secretary-moves.json` の
`build` と `shoot` に書き、秘書が 12 枚（6 ページ × PC・スマートフォン）を撮って `.ai/design/shots/` に置く（AUT-79・AUT-92）。
マスターは置かない（マスターの作業はない）。同じ変更で、全行が実在する PNG を指すこと（TC-039）を `scripts/check.sh` で確かめるようにする。
背景の画像（PS-093）や、比べの確かめ直し（PS-101）は待たない。撮ったときの画面で比べを書き、あとの変更で撮り直す。

## 範囲

12 枚がないまま `--require-shots` を `scripts/check.sh` に足すと全ビルドが落ちるので、2 つに分ける（PS-093 の前例）。

画像なしで進む部分（済み）:

- 変える: `tests/check_design.py` に `shots_placed` と `--require-shots-once-placed` を足し、`scripts/check.sh` の呼び出しに付ける
  （TC-065。部品。12 枚のどれも置かれていなければ TC-061 と同じ、1 枚でも置かれていれば TC-039 と同じ点検。記号リンクも置かれたものとして数える `[assumed]`）。
  テスト `tests/test_tc065_shots_once_placed.py`
- 変える: `.ai/tests/test-plan.md`・`.ai/roadmap.md` 4.・`.ai/design/shots/README.md`・`.ai/gaps.md`・`.ai/INDEX.md`

秘書が 12 枚を撮る部分（G-059。このチケットのジョブの中で）:

- 変える: `.secretary-moves.json` に下の `build` と `shoot` の 12 件を書く（秘書が撮って置く）
- 変える: `.ai/design/compare.md` の「撮った」を全行 `済み` にする（12 枚と同じ変更）。
  `scripts/check.sh` の呼び出しは変えない（`--require-shots-once-placed` は 12 枚が置かれた今 TC-039 と同じ点検になる）。
  本物のレポジトリの TC-039 は `tests/test_tc039_compare_rows.py` の `test_tc039_real_repo_all_twelve_shots` が確かめる
- 変える: `.ai/design/shots/README.md` の点検の節を今の状態に直す
- 変える: G-059 の行の理由に `残りはない` を書く。このチケットを `done` にする
- 変えない: `.ai/mvp.md`・`.ai/status.md`・モック・画像そのもの（秘書が撮って置く）

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86。済んでいるかは各チケットの `状態:`）
- 写す・撮る作業が済んでいる: 置く場所のファイルがレポジトリにある。ないときは、このチケットのジョブが作業ディレクトリの直下に `.secretary-moves.json` を書き、秘書が確かめて写す・撮る。形は `{"copy": [{"from": "<レポジトリの中の元のパス>", "to": "<置く場所>"}], "shoot": [{"page": "<slug>", "width": <幅>, "height": <高さ>, "to": "<置く場所>"}]}`（画像は `copy`、スクリーンショットは `shoot`。要らない方の鍵は書かない） `[assumed]`
  - このチケットの中身: `build` が 1 つと `shoot` が 12 件（AUT-92）。`build` は `{"command": ["sh", "-c", "DENY_LIST_FILE=tests/fixtures/deny-list.fake.txt sh scripts/build-site.sh && mv dist .secretary-build"]}`（秘書が撮る前に閉じた環境で作り、撮ったあと `.secretary-build/` を消す。出力はその場所に置く決まり）。`shoot` の `page` は slug でなく `.secretary-build/` の中のファイル（`.secretary-build/index.html` など。生成の出力の名前を `tools/build` で確かめて書く）。6 つのページを PC 1280×800 とスマートフォン 390×844 で撮り、`.ai/design/shots/<slug>-<pc|sp>.png` に置く。値は `.ai/design/shots/README.md` と同じ（G-059）

## 受け入れ確認

- [x] TC-065: `scripts/check.sh` から動き、1 枚だけ置いた・置いたのに行が未・置いたあとに欠けるで失敗するテストがあり、名前に TC-065 を含む
- [x] 12 枚のうち 1 枚を欠いた一時のデータで点検が失敗するテストがあり、名前に TC-039 を含む
- [x] `sh scripts/check.sh` が通る
- [x] TC-039: `compare.md` の全 12 行の「撮った」が `済み` で、`scripts/check.sh` の点検（`--require-shots-once-placed`。12 枚が置かれた今は TC-039 と同じ）と `test_tc039_real_repo_all_twelve_shots` が全行の実在する PNG を確かめる（G-059。12 枚は秘書が `shoot` で撮る）
- [x] G-059 の残りが直っている（行の理由に `残りはない（PS-097）` を書いた）
