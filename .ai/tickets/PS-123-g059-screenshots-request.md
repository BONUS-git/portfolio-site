# PS-123 G-059 比べのスクリーンショット 12 枚の依頼
状態: open
M: M1
種類: 確認の依頼 `[assumed]`
担当: マスター

## 目的
`.ai/design/compare.md` の「比べ」の表が指す、生成したページのスクリーンショット 12 枚を撮って置く（G-059）。
ジョブはブラウザを動かせず、画像のバイトも書けない。置かれたあと PS-097 が全行の確かめを `scripts/check.sh` に入れる。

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
3. 12 枚を上の置く場所に置き、`.ai/design/compare.md` の「撮った」の全行を `未（G-059）` から `済み` に直す。
   12 枚と全行の `済み` は同じコミットで置く（`scripts/check.sh` の点検が全行の `済み` と実在を求めるため）
4. 公開レポジトリなので、ブラウザの UI・アカウント名・個人の情報は写さない

## 依存
`.ai/roadmap.md` 4. の PS-097 の行の「置かれたあとの部分」のうち、このチケットのほかが done であること
（PS-116 が Developer の画面を変えるので、done になってから撮る）。

## 受け入れ確認
- [ ] 上の一覧の 12 枚の PNG が `.ai/design/shots/` にある
- [ ] `.ai/design/compare.md` の「撮った」の全行が `済み` である
- [ ] `sh scripts/check.sh` が通る
