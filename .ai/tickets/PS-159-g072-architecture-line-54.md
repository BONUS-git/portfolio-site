# PS-159 G-072 architecture.md の点検の呼び出しをそろえる
状態: done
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

- [x] `.ai/architecture.md` のデザインの点検の呼び出しが `--require-shots-once-placed` 付きで、`.ai/api.md`・`.ai/async.md`・`scripts/check.sh` とそろっている
- [x] `.ai/gaps.md` G-072 の理由が今の状態（PS-159 で済んだこと）に書き直され、根拠の列に PS-159 がある（`残りはない` は書かない。行は秘書が閉じる。AUT-87）
- [x] `.ai/roadmap.md` 4. にこのチケットの行がある
- [x] `sh scripts/check.sh` が通る
