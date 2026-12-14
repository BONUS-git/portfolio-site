# PS-034 機能一覧と優先順位を features.md に書く
状態: done
M: M1
種類: 設計の文書

## 目的

目標の受け入れ条件 2 を満たすため（マスターの指示の言葉のまま）。`.ai/mvp.md` の F-01〜F-13 を、`.ai/requirements.md` の
FR と区別の印・`.ai/roadmap.md` の M の割り当て・`.ai/gaps.md` の G にそろえて、機能の一覧と優先（M1 か その後）として
`.ai/features.md` に書く。設計の段階の `.ai/` の文書だけのチケットなので、同じ変更で切って done にする。

## 範囲

- 作る: `.ai/features.md`（書き方・1. 機能一覧・2. 最初に動かす最小の範囲（M1）・3. その後（M2 以降）・4. 入れないもの）
  - 1. の表の列は `| F-NN | 機能名 | 対応する FR-NNN | 優先（M1 か その後） | 理由 |`。F-01〜F-13 を 1 行ずつ載せる
  - 2. は M1 の F を中心の体験の一続きの順（`.ai/mvp.md`「最初に通す流れ」・`.ai/roadmap.md` M1-1〜M1-7）に並べ、各 F に理由を 1 行書く
  - 3. は M1 の外の機能を挙げ、どの行にも `.ai/gaps.md` の G-NNN を付け、外待ちの行に `[外待ち]` と書く
  - 各 F の区別は `.ai/requirements.md` のその F の FR の印に合わせる
- 変える: 地図 `.ai/INDEX.md`（「構想と MVP」に `.ai/features.md` の行、「チケット」に PS-034 の行）
- 変えない: `.ai/mvp.md`（確かめ済み）・`.ai/roadmap.md`（承認待ちの PS-026 と重なる）・`.ai/README.md`（`features.md` の行が既にある）・
  `.ai/gaps.md`・`.ai/open-questions.md`・ADR・図・`scripts/check.sh`・`.ai/status.md`
- 食い違い: `.ai/requirements.md`（1. の区別の印・3. F と FR の対応）・`.ai/api.md` 4.・`.ai/db.md`・`.ai/async.md` 2.・
  `.ai/gaps.md`（G-008 ほか向かう M が M2 の行）と照らし、食い違いはなかった。新しい要回答は立てない

## 依存

なし（`.ai/requirements.md` を書いた PS-027 は done）

## 受け入れ確認

- [x] `.ai/features.md` に機能一覧の表がある。`.ai/mvp.md` の F（F-01〜F-13）がすべて 1 行ずつ載り、各行に FR-NNN が 1 つ以上ある
- [x] `.ai/features.md` に節「最初に動かす最小の範囲（M1）」と節「その後（M2 以降）」がある
- [x] 「その後」の各行に G-NNN がある
- [x] `.ai/INDEX.md` に `.ai/features.md` の行がある
- [x] `sh scripts/check.sh` が通る

## 備考

- 秘書への問い: 「目標の受け入れ条件 2」が指すものはレポジトリの中で見つけられなかったので、目的には指示の言葉をそのまま書いた
- 秘書への問い: `.ai/roadmap.md` 4. の表に PS-034 の行を足すのは、roadmap を次に触る変更（PS-026 のあと）でよいか
- F-10 は 1 行のままにし、優先を「M1（受け取り側）・その後（BONUS 側）」とした。M1 は FR-031〜FR-033、FR-034・FR-040 は
  「その後」の G-008 の行にある（`.ai/roadmap.md` 1.・ADR 0003）
