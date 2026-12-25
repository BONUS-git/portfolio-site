# PS-148 G-045 OQ の状態の名前をそろえる
状態: done
M: M2
種類: 文書の更新
担当: ジョブ
親: なし
依存: なし

## 目的

`.ai/gaps.md` G-045。`.ai/open-questions.md` の状態の名前 `自分で決めた` が、CLAUDE.md の区分（要回答・決定・持ち越し）とそろっていない。
OQ-004・OQ-011〜OQ-025 を `決定` にし、「## 書き方」もそろえる。OQ-003・OQ-010 は `決定`（2026-12-25）なので、
その状態に従い、状態の名前だけが区分の名前になっているか確かめる。同じ名前を使う文書も同じ変更で直す。

## 範囲

- 変える: `.ai/open-questions.md`・
  `.ai/requirements.md` 冒頭の書き方の決まり（1 か所）・`.ai/gaps.md` G-003 に `自分で決めた` が残っていればその 1 か所（PS-133 が書き換えたあとの文言に合わせる）・
  `.ai/README.md` の `open-questions.md` の行（1 か所）
- 変える: `.ai/architecture.md` 3.・図 4 つ（`usecase-site.md`・`component-site.md`・`sequence-m1-build-view.md`・
  `sequence-m1-update-receive.md`）の見出し・`.ai/INDEX.md` の図の 2 行（同じ言い方の残り）
- 変える: `.ai/gaps.md` G-045 の理由の受け持ちを PS-148 にする
- 変える: `.ai/roadmap.md` 4. の表にこのチケットの行を足す
- 変えない: `.ai/mvp.md`・`.ai/status.md`・`standards/`

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本。AUT-86）。なし（OQ-003・OQ-010 の状態は `決定`）

## 受け入れ確認

- [x] 今の文書で `自分で決めた` の grep が 0 件である（除く: `.ai/reviews/`・`.ai/retros.md`・`.ai/tickets/`・`.ai/triage.md`・`.ai/status.md`・`.ai/INDEX.md` のチケットの題の写しの行）
- [x] 上の文書が、同じ状態の名前（要回答・決定・持ち越し）でそろい、OQ-003・OQ-010 の状態が `決定` である
- [x] `.ai/gaps.md` G-045 の理由が今の状態（PS-148 で済んだこと）に書き直され、根拠の列に PS-148 がある
- [x] `.ai/roadmap.md` 4. にこのチケットの行がある
- [x] `sh scripts/check.sh` が通る
