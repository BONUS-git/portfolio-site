# PS-146 G-041 図と空の文書の点検に通る形と失敗する形のテストを足す
状態: open
M: M2
種類: 実装
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-041。`scripts/check.sh` の図（`.ai/diagrams/`）の点検（`- FR:`・`- ADR:`・`- 確かめた M:` の行と Mermaid のブロックが
ちょうど 1 つ）と空の文書の点検に、通る形と失敗する形のテストがない。一時のディレクトリで通る形と失敗する形
（キーの行がない・Mermaid のブロックが 0 個や 2 個・空の文書）を作るテストを足し、既にテストを動かす `sh scripts/check.sh` の経路から動かす。

## 範囲

- 変える: `tests/` に点検のテストを足す（`scripts/check.sh` の命令は変えない）
- 変える: `.ai/tests/test-plan.md` に部品の TC を足し、テストにその番号を付ける（確かめない TC の番号は付けない）。`.ai/roadmap.md` 4. の行に TC の番号を書く
- 変える: `.ai/gaps.md` G-041 の理由の受け持ちを PS-146 にする
- 変える: `.ai/roadmap.md` 4. の表にこのチケットの行（TC の番号つき）を足す
- 変えない: `scripts/check.sh` の命令・`.ai/mvp.md`・`.ai/status.md`・`.github/workflows/check.yml`・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [ ] 通る形と、キーの行がない・Mermaid が 0 個・2 個・空の文書の失敗する形のテストがあり、`sh scripts/check.sh` から動く
- [ ] テスト項目書に部品の TC があり、テストにその番号が付いている
- [ ] `.ai/gaps.md` G-041 の理由の頭に `残りはない（PS-146）` がある
- [ ] `.ai/roadmap.md` 4. にこのチケットの行があり、TC の番号が書かれている
- [ ] `sh scripts/check.sh` が通る
