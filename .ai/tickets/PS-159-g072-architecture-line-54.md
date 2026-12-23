# PS-159 G-072 architecture.md の点検の呼び出しをそろえる
状態: open
M: M2
種類: 指摘の対応
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-072。`.ai/architecture.md` 54 行のデザインの点検の呼び出し（`--repo . --dist "$tmp/dist"`）に `--require-shots-once-placed` がない。
同じ文の後ろ・`.ai/api.md`・`.ai/async.md`・`scripts/check.sh` は付きなので、54 行の呼び出しを付きにそろえる。動きは変えない。

## 範囲

- 変える: `.ai/architecture.md` の呼び出し 1 か所。`.ai/gaps.md` G-072 の理由の受け持ちを PS-159 にする（「チケットは切らない」の文を消す）
- 変える: `.ai/roadmap.md` 4. の表にこのチケットの行を足す
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`scripts/`・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [ ] `.ai/architecture.md` のデザインの点検の呼び出しが `--require-shots-once-placed` 付きで、`.ai/api.md`・`.ai/async.md`・`scripts/check.sh` とそろっている
- [ ] `.ai/gaps.md` G-072 の理由の頭に `残りはない（PS-159）` がある
- [ ] `.ai/roadmap.md` 4. にこのチケットの行がある
- [ ] `sh scripts/check.sh` が通る
