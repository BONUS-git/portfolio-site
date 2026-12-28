# PS-204 G-075 デザインレビューのために本物の中身を content/ に置く
状態: open
M: M2
種類: マスターの作業 [assumed]
担当: マスター
親: PS-162
依存: PS-205

## 目的

PS-181 が撮る「本物の中身で生成したページのスクリーンショット」（FR-051）の前提である、Developer と Development の本物の中身を `content/` に置く。ジョブは本物の中身を作らない・推測で埋めない。

## 範囲

- 前提: 架空のサンプルの中身を前提にするテストが、本物の中身でも通るようになっていること（PS-205。`sh scripts/check.sh` が通るために要る）
- 前提: G-008 の BONUS 側の収集・生成と送りの経路（送る用の認証情報の発行を含む）が整っていること（外待ち。このチケットの Development の部分はこれが済むまで始められない）
- マスターが、マスクした本物の Developer の中身・ハンドル名・連絡先を `content/developer.json` に置く（`.ai/gaps.md` G-001。OQ-001・OQ-002 の決定に沿う）
- Development の本物の一覧は、BONUS から届いた更新をマスターが承認して `content/development.json` に入れる（G-008。範囲と契約は G-006・PS-134）
- `content/` に公開してよい本物の中身を置けることは ADR 0019 で決めた。実在の顧客名・個人情報は置かず、公開前検証と拒否の一覧（ADR 0020）で止める
- ジョブは `content/` を変えない。テストの直しは PS-205 が受け持つ

## 依存

- 前に要るもの: 頭の `依存:` の行（ID だけが正本）。上の範囲の G-008 の外待ちの前提は、依存の行に書けないため範囲に書く

## 受け入れ確認

- [ ] `content/developer.json` に「Developer A」と `example.invalid` が残っていない
- [ ] `content/development.json` に「プロジェクト A」と「（架空）」が残っておらず、BONUS 本体とこのサイトが「開発中」か「完了」の札で出る。`content/` のどこにも「プロジェクト A」と「（架空）」が残らず、`schema/development.schema.json` に URL の欄がない（REQ-038）
- [ ] 会社名・顧客名・案件名・個人名が出ていない（OQ-002 で公開すると決めたハンドル名と連絡先のリンクを除く。ADR 0019）
- [ ] `sh scripts/check.sh` が通る
