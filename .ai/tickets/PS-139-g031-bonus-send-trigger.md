# PS-139 G-031 BONUS の送りのきっかけと枝の重なりを決める
状態: open
M: M2
種類: 設計の文書
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-031。BONUS 側の送りのきっかけ（時刻か作業の区切りか）と、作業の枝が重なって `content/updates.json` の追記がぶつかったときの
扱いについて、暫定（作業の区切りごとに作業の枝を 1 つ・開いている取り込みの依頼は同時に 1 つまで）を決定にし、`docs/bonus-update.md` と
`.ai/api.md` 3.3 に書く。BONUS 側の処理はこのレポジトリの外なので、ここで書くのは契約。

## 範囲

- 変える: `docs/bonus-update.md`・`.ai/api.md` 3.3（決定の文。暫定の `[assumed]` を消す）
- 変える: 食い違う文書（`.ai/async.md`・`.ai/db.md` など。読んで確かめる）
- 変える: `.ai/gaps.md` G-031 の理由の受け持ちを PS-139 にする
- 変える: `.ai/roadmap.md` 4. の表にこのチケットの行を足す
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [ ] `docs/bonus-update.md` と `.ai/api.md` 3.3 に、作業の区切りごとに枝 1 つ・開いている依頼は同時に 1 つまで、が決定として書かれ、同じ数字・名前でそろっている
- [ ] `.ai/gaps.md` G-031 の理由の頭に `残りはない（PS-139）` がある
- [ ] `.ai/roadmap.md` 4. にこのチケットの行がある
- [ ] `sh scripts/check.sh` が通る
