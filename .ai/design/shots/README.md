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

1. ジョブが `.secretary-moves.json` の `build` と `shoot` に、生成するコマンドと撮る画面（1280×800・390×844）・置く場所を書く
   （`build` は `DENY_LIST_FILE=tests/fixtures/deny-list.fake.txt sh scripts/build-site.sh` で `dist/` を作り、`.secretary-build/` に移す）
2. 秘書が閉じた環境で作り、各ページを上の幅で撮って、このディレクトリに置く
3. `compare.md` の「撮った」は全行 `済み`。12 枚と `済み` は同じ変更で置く（撮り直しも同じ）

## 点検

`scripts/check.sh` は `tests/check_design.py` を `--require-shots-once-placed`（TC-065）で動かす。12 枚が置かれた今は
TC-039 と同じ点検（全行が `済み` で、実在する PNG を指す）になる。本物のレポジトリの 12 枚は
`tests/test_tc039_compare_rows.py` の `test_tc039_real_repo_all_twelve_shots` も `--require-shots` の形で確かめる。
12 枚は `.ai/gaps.md` G-059 の作業として PS-097 のジョブの `shoot` で撮った。
