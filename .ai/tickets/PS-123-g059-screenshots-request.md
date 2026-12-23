# PS-123 G-059 比べのスクリーンショット 12 枚の依頼
状態: 取り下げ
M: M1
種類: 確認の依頼 `[assumed]`
担当: 秘書

## 取り下げ

依頼の記録だけのチケットのため取り下げた。12 枚は PS-097 のジョブが `.secretary-moves.json` の `shoot` に書き、秘書が撮る（PS-122 と同じ扱い）。

## 目的
`.ai/design/compare.md` の「比べ」の表が指す、生成したページのスクリーンショット 12 枚を撮って置く（G-059）。
ジョブはブラウザを動かせず、画像のバイトも書けない。撮る道は PS-097 のジョブが書く `.secretary-moves.json` の `shoot` の 1 つだけで、
このチケットは依頼の記録（マスターは撮らない）。撮られたあと PS-097 が `compare.md` の直しと全行の確かめを `scripts/check.sh` に入れる。

## 一覧
値は `.ai/design/shots/README.md` と同じ。

| 画面 | PC（1280×800） | スマートフォン（390×844） |
|---|---|---|
| overview | `.ai/design/shots/overview-pc.png` | `.ai/design/shots/overview-sp.png` |
| development | `.ai/design/shots/development-pc.png` | `.ai/design/shots/development-sp.png` |
| metrics | `.ai/design/shots/metrics-pc.png` | `.ai/design/shots/metrics-sp.png` |
| architecture | `.ai/design/shots/architecture-pc.png` | `.ai/design/shots/architecture-sp.png` |
| developer | `.ai/design/shots/developer-pc.png` | `.ai/design/shots/developer-sp.png` |
| updates | `.ai/design/shots/updates-pc.png` | `.ai/design/shots/updates-sp.png` |

## 手順
1. `DENY_LIST_FILE=tests/fixtures/deny-list.fake.txt sh scripts/build-site.sh` で `dist/` を作る
2. `dist/` の各ページをブラウザで開き、上の幅で撮る（スマートフォンはブラウザの端末の表示）。ページの一番上から、画面の幅いっぱいで撮る
3. 12 枚を上の置く場所に置く。`.ai/design/compare.md` の「撮った」の全行を `済み` に直すのは PS-097（ジョブ）で、
   12 枚と同じコミットで置く（`scripts/check.sh` の点検が全行の `済み` と実在を求めるため）
4. 公開レポジトリなので、ブラウザの UI・アカウント名・個人の情報は写さない

## 依存
`.ai/roadmap.md` 4. の PS-097 の行の「置かれたあとの部分」の前に要るものが done であること
（PS-131 が Developer の画面を変えるので、done になってから撮る。撮るのは PS-097 の `shoot`）。

## 受け入れ確認
- [ ] 上の一覧の 12 枚の PNG が `.ai/design/shots/` にある
- [ ] `sh scripts/check.sh` が通る
