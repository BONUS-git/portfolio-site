# 0019 — 秘書の段階の評価（2026-12-23・実装・M1）

秘書の段階の評価（2026-12-23・実装・M1）。秘書（固定コード）が評価の記録から書いた（DLG-18・AUT-57）。

## 観点ごとの所見

- 方向性: M1 の範囲はブリーフと MVP（F-01〜F-13）から外れていない。範囲も膨らんでいない。ただし M1 の FR-041（Developer の連絡先。OQ-002 の答えと ADR 0010 で決まったもの）は実装されないまま残っている。担当の PS-116 が取り下げられ、代わりのチケットもない。
- 妥当性: roadmap の M1-5 は、連絡先が出ることを済んだ形で書いている（G-002・PS-116）。test-plan の TC-031 も、連絡先のリンクが出ることを求めている。ところが tests/test_tc031_developer_page.py は『連絡先』が出ないことを確かめていて、文書と真逆になっている。背景の画像の道は G-057・G-060 でそろった。それでも check.sh 174 行目と PS-104 には『マスターが置く』が残る。
- チケットの質: PS-116・PS-122・PS-123 が、決まりにない『状態: 取り下げ』で M1 に残っている。PS-116 は取り下げたのに、G-002・roadmap・INDEX はまだ PS-116 を受け持ちとして指す。PS-130 はコメントの 2 行を直すだけなのに、マスターの承認を待つ 1 枚になっている。同じ check.sh を変える PS-097 と分かれている。
- 成果物の質: test-plan の『M1 の FR にすべて TC がある』は形の上では満たしている。しかし TC-068 のテストのファイルはない。TC-031 のテストは FR-041 と逆のことを確かめていて、FR-041 を満たさないまま通る。retros.md の記録は今も 6 件で、PS-116 の取り下げ・CI の赤（PS-121）・依頼 2 枚の取り下げ・Revert が載っていない。
- 進め方: 前の評価のとおり PS-093・PS-099・PS-101・PS-124 は出て、背景の画像は assets/ に入った。一方で依存のない PS-111 と、出せる状態の PS-097 は、今回も出されていない。PS-116 は 2 回の失敗で取り下げられた。分けて切り直さないまま、FR の実装に穴が開いている。

## 指摘

### R-068 — M1 の FR-041 が未実装のまま PS-116 を取り下げた

- 区別: 重大
- 評価の ID: E-048
- 観点: 成果物の質
- 行き先: チケット
- 場所: .ai/tickets/PS-116-g002-developer-contacts.md／schema/developer.schema.json／tests/test_tc031_developer_page.py／.ai/tests/test-plan.md TC-031・TC-068／.ai/roadmap.md M1-5・4.／.ai/gaps.md G-002
- 根拠: .ai/tickets/PS-116-g002-developer-contacts.md, .ai/requirements.md, .ai/roadmap.md, .ai/tests/test-plan.md, tests/test_tc031_developer_page.py
- 何が: FR-041 は M1 の FR で、ADR 0010 は採用になっている。それなのに schema/・content/・tools/・templates/・tests/ のどこにも `contacts` がない。TC-068 のテストのファイルもなく、verify-tests.tsv にも行がない。test_tc031_display_name_is_developer_a_and_no_contact は、main に『連絡先』・mailto:・tel: が出ないことを確かめている。これは test-plan の TC-031（`https://example.invalid/contact` の連絡先の枠が出る）と真逆である。PS-116 は『2 回直しても突合を通らず』として取り下げられたが、G-002 の受け持ちは PS-116 のままで、open のチケットがない（固定の点検でも G-002 は 1 件の漏れ）。roadmap の M1-5 は、連絡先が出ることを受け入れ条件として済んだ形で書いている。M1 の FR を満たさないまま、テストが逆の内容で通っている。
- 直し方: G-002 を題に持つ新しいチケットを、1 回の変更の大きさで切る。そのチケットで、スキーマ・サンプル・テンプレート・developer.py に contacts を足す。TC-031 のテストを test-plan のとおりに直し、TC-068 のテストと tsv の行を足す。同じ変更で、roadmap 4. の行と G-002 の受け持ちを新しいチケットに直す。

### R-069 — 出せる PS-097 が出されず shoot が未記入

- 区別: 中
- 評価の ID: E-049
- 観点: 進め方
- 行き先: 持ち越し（仕分け）
- 場所: .ai/tickets/PS-097-g059-compare-screenshots.md／レポジトリ直下（.secretary-moves.json なし）／.ai/design/shots/
- 根拠: .ai/tickets/PS-097-g059-compare-screenshots.md, .ai/gaps.md
- 何が: PS-097 の依存（PS-081・PS-095・PS-096・PS-098）はすべて done で、背景の画像も置かれた。それでも build と shoot の 12 件は .secretary-moves.json に書かれておらず、`--require-shots` への切り替えも残っている。M1 の最後の実装のチケットで、M1 の達成を止めている。
- 直し方: PS-097 を M1 の次の変更として出す。ジョブが .secretary-moves.json に build と shoot の 12 件を書き、秘書が撮ったあとに compare.md と check.sh の切り替えを済ませる。

### R-070 — コメントだけの PS-130 が承認待ちで M1 に残る

- 区別: 軽微
- 評価の ID: E-050
- 観点: 進め方
- 行き先: 持ち越し（仕分け）
- 場所: .ai/tickets/PS-130-g071-check-sh-background-comment.md／.ai/tickets/PS-097-g059-compare-screenshots.md
- 根拠: .ai/tickets/PS-130-g071-check-sh-background-comment.md, .ai/tickets/PS-097-g059-compare-screenshots.md, .ai/gaps.md
- 何が: PS-130 は check.sh のコメント 2 行を直すだけの 1 枚で、マスターの承認を待つ。PS-097 も check.sh を変えるので、同じく承認を待つ。承認待ちが 2 回に分かれ、M1 の終わりを遅らせる。
- 直し方: PS-130 の範囲を PS-097 の変更にまとめ、PS-130 は done にして取り下げの節に理由を書く。
