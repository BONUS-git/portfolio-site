# PS-026 G-028 roadmap の M の行を FR-NNN で書く
状態: open
M: M1
種類: 設計の文書

## 目的

`.ai/gaps.md` G-028。`.ai/roadmap.md` の M の行（今は `- M1: F-01〜F-13（…）`）は F の番号で書き、FR-NNN で書く形と FR の
番号づけは決めていない（`[assumed]`）。設計（詳細）で要求仕様 `.ai/requirements.md` を書いたあとに、M の行を FR-NNN で書き、
暫定を終える（`.ai/reviews/0003-phase-evaluation-2026-12-13.md` の R-017）。

## 範囲

- 変える: `.ai/roadmap.md`「1. M の一覧」の M の行を、`.ai/requirements.md` の FR-NNN で書く（M1 の行は F-01〜F-13 にあたる FR の
  範囲、M2 の行は M2 に向ける FR）。F-NN と FR-NNN の対応が `.ai/requirements.md` から引けるようにする
- 変える: `.ai/gaps.md` G-028 の理由の列に `残りはない` と、このチケットを書く
- 変える（食い違いがあるとき）: `.ai/roadmap.md` を参照する地図 `.ai/INDEX.md` の行と図の `- FR:` の行を、同じ番号にそろえる
- 変えない: `.ai/mvp.md`（F の番号と中身は変えない）・`.ai/status.md`

## 依存

- `.ai/requirements.md`（FR-NNN の番号づけが決まってから。それを書くチケットのあとに取る）

## 受け入れ確認

- [ ] `.ai/roadmap.md`「1. M の一覧」の M の行が FR-NNN で書かれ、F-NN だけで書いた M の行がない
- [ ] `.ai/roadmap.md` の M の行の FR-NNN が、すべて `.ai/requirements.md` にある
- [ ] `.ai/gaps.md` G-028 の理由の列に `残りはない` がある
- [ ] この変更で `.ai/mvp.md` が変わっていない
- [ ] 変えたファイルに、利用者のホームを指す絶対パスが含まれない（`grep -e '/Use''rs/' -e '/ho''me/'` が 0 件）
- [ ] `sh scripts/check.sh` が通る
