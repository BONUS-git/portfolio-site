# PS-114 G-066 open のチケットの 5 行目に `担当:` の行を足す
状態: open
M: M1
種類: 持ち越しの整理
担当: ジョブ

## 目的

秘書の点検（check:consolidation）は、open のチケットの 2〜5 行目が `状態:`・`M:`・`種類:`・`担当:` の順であることを求める。
PS-093・PS-097・PS-099・PS-101・PS-111・PS-113 の 6 枚は 5 行目に `担当:` がない（`.ai/gaps.md` G-066）。

## 範囲

- 変える: 次の 6 枚の 4 行目（`種類:`）のすぐ後ろに `担当: ジョブ` の 1 行を足す。ほかの行は変えない `[assumed]`
  （マスターの作業は各チケットの本文と PS-113 の依頼が受け持ち、チケットの作業そのものはジョブが行う）
  - `.ai/tickets/PS-093-g057-background-image.md`
  - `.ai/tickets/PS-097-g059-compare-screenshots.md`
  - `.ai/tickets/PS-099-g060-og-image-exists.md`
  - `.ai/tickets/PS-101-r046-recheck-compare-boundary.md`
  - `.ai/tickets/PS-111-g063-repo-scan-non-utf8-names.md`
  - `.ai/tickets/PS-113-r059-master-work-requests.md`
- 変える: `.ai/gaps.md` G-066 の理由の頭に `残りはない（PS-114）。` を足す
- 変えない: `.ai/mvp.md`・`.ai/status.md`・6 枚の本文

## 依存

なし

## 受け入れ確認

- [ ] 上の 6 枚の 2〜5 行目が `状態:`・`M:`・`種類:`・`担当:` の順で、5 行目が `担当: ジョブ`・`担当: 秘書`・`担当: マスター` のどれか
- [ ] `.ai/gaps.md` G-066 の理由に `残りはない（PS-114）` がある
- [ ] `sh scripts/check.sh` が通る
