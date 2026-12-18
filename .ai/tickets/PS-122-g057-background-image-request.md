# PS-122 G-057 背景の画像の依頼
状態: open
M: M1
種類: 画像の依頼
担当: マスター
置く場所: assets/background.jpg

## プロンプト
新しい絵は作らない。確かめたモックの画像 `.ai/design/mock/master-images/20261211-948c3381-01.jpg` と
同じバイトの画像を返してほしい。再圧縮・寸法の変更・メタデータの書き換えはしない。

## 説明
この画像は、サイトの背景（`assets/style.css` の `url("background.jpg")`）と、各ページの `og:image` に使う
（ADR 0011・FR-001・FR-035・FR-036）。同じバイトかどうかは TC-063（`check_background`）と TC-064
（`--require-background`）が確かめる。返された画像は秘書が `assets/background.jpg` に置く。
置かれたあと、PS-093・PS-099・PS-101 が進む。置かれるまでは背景が地の色（`--bg`）になるだけで、生成と検査は通る。

## 依存
なし

## 受け入れ確認
- [ ] `assets/background.jpg` がモックの画像とバイトが同じ（`cmp -s .ai/design/mock/master-images/20261211-948c3381-01.jpg assets/background.jpg`）
- [ ] `sh scripts/check.sh` が通る
