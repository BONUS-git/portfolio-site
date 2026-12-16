# スクリーンショットの置き場

`.ai/design/compare.md` の「比べ」の表が指す、生成したページのスクリーンショットを置く。
空のディレクトリは git に載らないので、置き場をこの文書で作っている。

## 名前

`<slug>-<pc|sp>.png`。slug は `overview`・`development`・`metrics`・`architecture`・`developer`・`updates` の 6 つ、
`pc` は PC、`sp` はスマートフォン。全部で 12 枚（例: `overview-pc.png`）。

## 撮る範囲

- PC は 1280×800、スマートフォンは 390×844 `[assumed]`
- ページの一番上から、画面の幅いっぱいで撮る

## 手順

1. `DENY_LIST_FILE=tests/fixtures/deny-list.fake.txt sh scripts/build.sh` で `dist/` を作る
2. `dist/` の各ページをブラウザで開き、上の幅で撮る（スマートフォンはブラウザの端末の表示）
3. 画像をこのディレクトリに置き、`compare.md` の「撮った」を `未（G-059）` から `済み` に直す

## 点検

`tests/check_design.py` の TC-061 が、「撮った」が `済み` の行のファイルが実在し、先頭が PNG の印であることを確かめる。
12 枚を置いたら、PS-097 が全行の `済み` と TC-039（`--require-shots`。全行が実在する PNG）を `scripts/check.sh` に入れる。
撮るのは `.ai/gaps.md` G-059 の作業（マスターが M1-7 で置く）。
