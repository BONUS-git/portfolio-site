# PS-141 G-033 BONUS の作業の枝の後片づけを決める
状態: open
M: M2
種類: 設計の文書
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-033。取り込んだあと・断ったあとの作業の枝 `bonus/update-<YYYYMMDD-HHMM>` の後片づけを決める
`[assumed]`: 取り込んだ枝は版管理のレポジトリの設定（取り込み後の自動削除）で消し、断った枝は秘書が消す。ジョブは版管理の設定を書かないので、
設定はマスターか秘書の作業として `.ai/environment.md` の「マスターが用意するもの」の表に行を足す。枝を消しても取り込んだコミットは
主の枝の履歴に残る。

## 範囲

- 変える: `.ai/db.md` 3.9・`docs/bonus-update.md`・`.ai/environment.md`（「マスターが用意するもの」の表に 5 列で 1 行）
- 変える: `.ai/gaps.md` G-033 の理由の受け持ちを PS-141 にする
- 変える: `.ai/roadmap.md` 4. の表にこのチケットの行を足す
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`.github/`・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [ ] `.ai/db.md` 3.9 と `docs/bonus-update.md` に、取り込んだ枝・断った枝の後片づけ（誰が・いつ）が決定として書かれ、そろっている
- [ ] `.ai/environment.md` の「マスターが用意するもの」の表に、枝の自動削除の設定の行が 5 列で足され、`sh scripts/check.sh` の点検を通る
- [ ] `.ai/gaps.md` G-033 の理由の頭に `残りはない（PS-141）` がある
- [ ] `.ai/roadmap.md` 4. にこのチケットの行がある
- [ ] `sh scripts/check.sh` が通る
