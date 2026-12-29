# PS-222 M2 のデプロイにかかわるマスターのチケットをどの M で済ませるかを問う
状態: done
M: M2
種類: 要回答の反映
担当: ジョブ
親: なし
依存: なし

## 目的

M2 の達成は、担当がマスターの open のチケット PS-211〜PS-217 で止まっている。
これらの多くはデプロイや外のサービスの利用を前提にし、目標の制約（デプロイと外のサービスの利用をしない）の中では済ませられない。
M2 に残すか、デプロイの段階（次の M など）に移すかは、M の範囲・公開の時期・お金にかかわりマスターにしか決められないので、要回答 OQ-028 に立てる。

## 範囲

- 変える: `.ai/open-questions.md`（OQ-028 を足す）、`.ai/INDEX.md`（このチケットの行）、`.ai/roadmap.md` 4.（このチケットの行 [assumed]）
- 変えない: PS-211〜PS-217 のチケット・`.ai/gaps.md`・`.ai/roadmap.md` 1.・3.・`.ai/deploy/readiness.md`・ADR・`.ai/mvp.md`・`.ai/status.md`・`standards/`・`scripts/check.sh`
  （答えで覆りうる書き換えは、答えを受けた変更で行う）

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本）

## 受け入れ確認

- [x] `.ai/open-questions.md` に OQ-028 の節があり、`- 止める M: M2` の行・PS-211〜PS-217 の ID・案 A・B・C が書かれている
- [x] `.ai/INDEX.md` に `.ai/tickets/PS-222-m2-deploy-bound-master-tickets-oq.md` の行がある
- [x] PS-211〜PS-217 のチケットのファイルは変えていない
- [x] `sh scripts/check.sh` が通る
