# PS-114 G-066 open のチケットの 5 行目に `担当:` の行を足す
状態: done
M: M1
種類: 持ち越しの整理
担当: ジョブ

## 目的

秘書の点検（check:consolidation）は、open のチケットの 2〜5 行目が `状態:`・`M:`・`種類:`・`担当:` の順であることを求める。
PS-093・PS-097・PS-099・PS-101・PS-111・PS-113 の 6 枚は 5 行目に `担当:` がない（`.ai/gaps.md` G-066）。

## 範囲

- 変える: 次の 6 枚の 4 行目（`種類:`）のすぐ後ろに `担当:` の 1 行を足す。ほかの行は変えない
  - 担当の決め方: コードと文書を変えて済むものはジョブ。マスターが渡した画像を決まった場所に写すだけのもの、
    スクリーンショットを撮るだけのものは秘書。マスターにしかできないもの（決める・用意する・実機で確かめる・新しい絵を作る）はマスター
  - `.ai/tickets/PS-093-g057-background-image.md`: 秘書。マスターが渡した `.ai/design/mock/master-images/20261211-948c3381-01.jpg` をバイトそのままで `assets/background.jpg` に写すのを待っている
  - `.ai/tickets/PS-097-g059-compare-screenshots.md`: 秘書。スクリーンショット 12 枚を撮って `.ai/design/shots/` に置くのを待っている
  - `.ai/tickets/PS-099-g060-og-image-exists.md`: 秘書。前に要る PS-093 と同じく、背景の画像を写すのを待っている
  - `.ai/tickets/PS-101-r046-recheck-compare-boundary.md`: ジョブ。確かめ直しと文書の直しだけで済む
  - `.ai/tickets/PS-111-g063-repo-scan-non-utf8-names.md`: ジョブ。`tools/verify/repo_scan.py` とテスト・文書を変えれば済む
  - `.ai/tickets/PS-113-r059-master-work-requests.md`: ジョブ。依頼のチケットを足して文書を直す作業。担当の行を足すだけで、本文と状態は変えない
- 変える: `.ai/gaps.md` G-066 の理由の頭に `残りはない（PS-114）。` を足す
- 変えない: `.ai/mvp.md`・`.ai/status.md`・6 枚の本文

## 依存

なし

## 受け入れ確認

- [x] 上の 6 枚の 2〜5 行目が `状態:`・`M:`・`種類:`・`担当:` の順で、5 行目が `担当: ジョブ`・`担当: 秘書`・`担当: マスター` のどれか
- [x] `.ai/gaps.md` G-066 の理由に `残りはない（PS-114）` がある
- [x] `sh scripts/check.sh` が通る
