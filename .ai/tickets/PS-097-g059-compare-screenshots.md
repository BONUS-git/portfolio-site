# PS-097 G-059 比べのスクリーンショット 12 枚の確かめを check.sh に入れる
状態: open
M: M1
種類: 実装

## 目的

`.ai/gaps.md` G-059 の中身。ジョブはスクリーンショットを撮れないので、PS-081 のあとにマスターが 12 枚（6 ページ × PC・
スマートフォン）を `.ai/design/shots/` に置く（M1-7 でマスターが確かめるものに入れる作業）。置かれたあと、全行が実在する
PNG を指すこと（TC-039）を `scripts/check.sh` で確かめるようにする。

## 範囲

- 変える: `.ai/design/compare.md` の「撮った」を全行 `済み` にする。`tests/check_design.py` に足してある `--require-shots` を
  `scripts/check.sh` の点検に足す（TC-039。12 枚のどれかが欠ける・PNG でないと失敗する）
- 変える: `.ai/design/shots/README.md` の「撮った」の説明を今の状態に直す
- 変える: `.ai/gaps.md` G-059 の理由の頭を `残りはない（PS-098・PS-097）` にする
- 変えない: `.ai/mvp.md`・`.ai/status.md`・モック・画像そのもの（マスターが置く）

## 依存

- `.ai/roadmap.md` 4. の表のこのチケットの行の「前に要るもの」が done。12 枚の PNG が `.ai/design/shots/` に置かれている
  （マスターの作業。置かれていなければ、このチケットは始めない）

## 受け入れ確認

- [ ] TC-039: `compare.md` の全 12 行の「撮った」が `済み` で、`scripts/check.sh` の点検が全行の実在する PNG を確かめる
- [ ] 12 枚のうち 1 枚を欠いた一時のデータで点検が失敗するテストがあり、名前に TC-039 を含む
- [ ] G-059 の理由に `残りはない` がある
- [ ] `sh scripts/check.sh` が通る
