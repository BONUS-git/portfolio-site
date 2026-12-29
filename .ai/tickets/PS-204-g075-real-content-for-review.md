# PS-204 G-075 デザインレビューのために本物の中身を content/ に置く
状態: open
M: M2
種類: マスターの作業 [assumed]
担当: マスター
親: PS-162
依存: PS-205, PS-210

## 目的

PS-181 が撮る「本物の中身で生成したページのスクリーンショット」（FR-051）の前提である、Developer と Development の本物の中身を `content/` に置く。ジョブは本物の中身を作らない・推測で埋めない。

## 範囲

- 前提: 架空のサンプルの中身を前提にするテストが、本物の中身でも通るようになっていること（PS-205。`sh scripts/check.sh` が通るために要る）
- BONUS の送りの経路（G-008。送る用の認証情報の発行を含む）は M3 で確かめるので、このチケットはその経路を待たない `[assumed]`
- マスターが、マスクした本物の Developer の中身・ハンドル名・連絡先を `content/developer.json` に置く（`.ai/gaps.md` G-001。OQ-001・OQ-002 の決定に沿う）
- Development の本物の一覧は、BONUS 側が生成した一覧をマスターが確かめ、`content/development.json` に置く（範囲と契約は G-006・PS-134）。
  経路を通る最初の実際の更新は M3（G-008）で確かめる
- 置く前に、手元で用意した本物の拒否の一覧（レポジトリの外）を `DENY_LIST_FILE` で渡し、公開前検証を通す（ADR 0019・ADR 0020）
- `content/` に公開してよい本物の中身を置けることは ADR 0019 で決めた。実在の顧客名・個人情報は置かず、公開前検証と拒否の一覧（ADR 0020）で止める
- ジョブは `content/` を変えない。テストの直しは PS-205 が受け持つ

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本）

## 受け入れ確認

- [ ] `content/developer.json` に「Developer A」と `example.invalid` が残っていない
- [ ] `content/development.json` に「プロジェクト A」と「（架空）」が残っておらず、BONUS 本体とこのサイトが「開発中」か「完了」の札で出る。`content/` のどこにも「プロジェクト A」と「（架空）」が残らず、`schema/development.schema.json` に URL の欄がない（REQ-038）
- [ ] 会社名・顧客名・案件名・個人名が出ていない（OQ-002 で公開すると決めたハンドル名と連絡先のリンクを除く。ADR 0019）
- [ ] 手元の本物の拒否の一覧を `DENY_LIST_FILE` で渡した公開前検証が、`content/` を通した（一覧はレポジトリにない）
- [ ] `sh scripts/check.sh` が通る
