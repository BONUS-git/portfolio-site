# PS-198 G-104 api.md の FR と受け持つ層に M2 の FR を足す
状態: done
M: M2
種類: 設計の文書
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-104 の残り。`.ai/api.md` 4. の表が FR-041 で止まっているため、点検（`check:consolidation`）が
FR-042・FR-048〜FR-057 の 11 件を「api・db・async のどれにも出てこない」と数える。FR-042〜FR-058 の受け持つ層を書く。
層の既定 `[assumed]`: FR-051・FR-052 は「画面のみ」、ほかは「生成」。理由の列は `.ai/requirements.md` の各 FR の文に合わせる。

## 範囲

- 変える: `.ai/api.md` 4.（表の行と件数の行）。必要なら `.ai/api.md` 冒頭の FR の範囲の書き方
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`.ai/allocation.md`・`standards/`・`.github/`・`scripts/check.sh` の命令

## 受け入れ確認

- [ ] 表に FR-042〜FR-058 が 1 行ずつあり、層が「生成」「データ」「定時の処理」「画面のみ」のどれか 1 つ
- [ ] 件数の行が表の行の数と同じ
- [ ] 点検の「api・db・async のどれにも出てこない M2 の FR」が 0 件になる
- [ ] `sh scripts/check.sh` が通る
