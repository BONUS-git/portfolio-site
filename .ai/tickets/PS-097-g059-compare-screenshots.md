# PS-097 G-059 比べのスクリーンショット 12 枚の確かめを check.sh に入れる
状態: open
M: M1
種類: 実装
担当: ジョブ

## 目的

`.ai/gaps.md` G-059 の中身。ジョブはスクリーンショットを撮れないので、PS-081 のあとにマスターが 12 枚（6 ページ × PC・
スマートフォン）を `.ai/design/shots/` に置く（M1-7 でマスターが確かめるものに入れる作業）。置かれたあと、全行が実在する
PNG を指すこと（TC-039）を `scripts/check.sh` で確かめるようにする。

## 範囲

12 枚がないまま `--require-shots` を `scripts/check.sh` に足すと全ビルドが落ちるので、2 つに分ける（PS-093 の前例）。

画像なしで進む部分（済み）:

- 変える: `tests/check_design.py` に `shots_placed` と `--require-shots-once-placed` を足し、`scripts/check.sh` の呼び出しに付ける
  （TC-065。部品。12 枚のどれも置かれていなければ TC-061 と同じ、1 枚でも置かれていれば TC-039 と同じ点検。記号リンクも置かれたものとして数える `[assumed]`）。
  テスト `tests/test_tc065_shots_once_placed.py`
- 変える: `.ai/tests/test-plan.md`・`.ai/roadmap.md` 4.・`.ai/design/shots/README.md`・`.ai/gaps.md`・`.ai/INDEX.md`

マスターが 12 枚を置いたあと（G-059）:

- 変える: `.ai/design/compare.md` の「撮った」を全行 `済み` にする（12 枚と同じコミットで置くなら、マスターの変更に含まれる）。
  `scripts/check.sh` の `--require-shots-once-placed` を `--require-shots`（TC-039）に替える
- 変える: `.ai/design/shots/README.md` の点検の節を今の状態に直す
- 変える: `.ai/gaps.md` G-059 の理由の頭を `残りはない（PS-098・PS-097）` にする。このチケットを `done` にする
- 変えない: `.ai/mvp.md`・`.ai/status.md`・モック・画像そのもの（マスターが置く）

## 依存

- 画像なしで進む部分: なし
- 置かれたあとの部分: `.ai/roadmap.md` 4. の表のこのチケットの行の「前に要るもの」が done。12 枚の PNG が `.ai/design/shots/` に置かれている
  （G-059。置く道は次の項の `shoot` だけで、PS-123 は前に要るものに入れない依頼の記録。`compare.md` の「撮った」を `済み` に直すのはこのチケットのジョブ）
- 写す・撮る作業が済んでいる: 置く場所のファイルがレポジトリにある。ないときは、このチケットのジョブが作業ディレクトリの直下に `.secretary-moves.json` を書き、秘書が確かめて写す・撮る。形は `{"copy": [{"from": "<レポジトリの中の元のパス>", "to": "<置く場所>"}], "shoot": [{"page": "<slug>", "width": <幅>, "height": <高さ>, "to": "<置く場所>"}]}`（画像は `copy`、スクリーンショットは `shoot`。要らない方の鍵は書かない） `[assumed]`
  - このチケットの中身: `shoot` が 12 件。6 つのページを PC 1280×800 とスマートフォン 390×844 で撮り、`.ai/design/shots/<slug>-<pc|sp>.png` に置く。値は `.ai/design/shots/README.md` と同じ（G-059）

## 受け入れ確認

- [x] TC-065: `scripts/check.sh` から動き、1 枚だけ置いた・置いたのに行が未・置いたあとに欠けるで失敗するテストがあり、名前に TC-065 を含む
- [x] 12 枚のうち 1 枚を欠いた一時のデータで点検が失敗するテストがあり、名前に TC-039 を含む
- [x] `sh scripts/check.sh` が通る
- [ ] TC-039: `compare.md` の全 12 行の「撮った」が `済み` で、`scripts/check.sh` の点検が `--require-shots` で全行の実在する PNG を確かめる（G-059）
- [ ] G-059 の理由に `残りはない` がある（G-059）
