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

1. `DENY_LIST_FILE=tests/fixtures/deny-list.fake.txt sh scripts/build-site.sh` で `dist/` を作る
2. `dist/` の各ページをブラウザで開き、上の幅で撮る（スマートフォンはブラウザの端末の表示）
3. 画像をこのディレクトリに置き、`compare.md` の「撮った」を `未（G-059）` から `済み` に直す。
   12 枚と全行の `済み` は同じコミットで置く（1 枚でも置くと、`scripts/check.sh` の点検が全行の `済み` と実在を求めるため）

## 点検

`scripts/check.sh` は `tests/check_design.py` を `--require-shots-once-placed`（TC-065）で動かす。12 枚のどれも置かれていなければ
TC-061 と同じ点検（「撮った」が `済み` の行のファイルが実在し、先頭が PNG の印であること。`未（G-059）` の行は通す）、
1 枚でも置かれていれば TC-039 と同じ点検（全行が `済み` で、実在する PNG を指す）になる。
12 枚を置いたあと、PS-097 が呼び出しを `--require-shots`（TC-039）に替える。
撮るのは `.ai/gaps.md` G-059 の作業（マスターが M1-7 で置く。依頼は PS-123）。
