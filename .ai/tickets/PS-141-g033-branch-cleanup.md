# PS-141 G-033 BONUS の作業の枝の後片づけを決める
状態: done
M: M2
種類: 設計の文書
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-033。取り込んだあと・断ったあとの作業の枝 `bonus/update-<YYYYMMDD-HHMM>` の後片づけを決める
`[assumed]`: 取り込んだ枝は版管理のレポジトリの設定（取り込み後の自動削除）で消し、断った枝は秘書が消す。ジョブは版管理の設定を書かないので、
設定はマスターの用意として `.ai/deploy/readiness.md` の準備の表に置く（設定は道具ではなく `--version` で確かめられないので、
`.ai/environment.md` の表には行を足さず、足さない理由の注記だけを書く）。枝を消しても取り込んだコミットは
主の枝の履歴に残る。

## 範囲

- 変える: `.ai/db.md` 3.9・`docs/bonus-update.md`・`.ai/environment.md`（表には行を足さず、足さない理由の注記 1 つ）
- 変える: `.ai/gaps.md` G-033 の理由の受け持ちを PS-141 にする
- 変える: `.ai/roadmap.md` 4. の表にこのチケットの行を足す
- 変える: `.ai/deploy/readiness.md` の準備の表（設定の行）・`.ai/features.md`（FR-040 の行）・`.ai/gaps.md` G-097（PRE-089 の食い違い）
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`.github/`・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）

## 受け入れ確認

- [x] `.ai/db.md` 3.9 と `docs/bonus-update.md` に、取り込んだ枝・断った枝の後片づけ（誰が・いつ）が決定として書かれ、そろっている
- [x] `.ai/deploy/readiness.md` の準備の表に、枝の自動削除の設定の行（マスターの用意が要る）がある。`.ai/environment.md` に、その表に行を足さない理由の注記がある
- [x] `.ai/gaps.md` G-033 の理由の頭に `残りはない（PS-141）` がある
- [x] `.ai/roadmap.md` 4. にこのチケットの行がある
- [x] `sh scripts/check.sh` が通る
