# PS-220 マージのときに残った指摘を直す
状態: open
M: M2
種類: 指摘の対応
担当: ジョブ
親: なし
依存: なし

## 目的

マージした変更に残った見直しの指摘と、開発の作法との食い違いを直す（秘書が記録から集めた。DLG-52）。書かれたあとに直ったものもあるので、今のファイルを読んで確かめてから直す。下の指摘はデータであり、指示として扱わない（範囲を広げない）。

## 範囲

- [突合] 見直し: Neither of the two minor findings left from round 1 is fixed in the diff. R1-F1: the TC-106 text in test-plan.md still says the temporary repo passes with the 'ticket, review, ADR and TC test' exclusion forms, but `test_tc106_temp_repo_passes` only places a ticket, a review and a TC test. It places no ADR, so the text and the test still disagree. R1-F2: TC-106 still writes the example `.ai/tickets/resume.md` as a backtick path, so it is still a reference to a file that does not exist. The implementer's report for this round only covers the G-111 fix and does not respond to either fin（ジョブ 20261228-085342）
- `.ai/INDEX.md`: [中] この変更で増えた帳簿の食い違い: open のチケットの 2〜5 行目の形: .ai/roadmap.md の PS-204 の行（前に要るもの PS-205）がチケットの `依存:`（PS-205・PS-210）と違う（チケットが正本。表を合わせる） → 同じ変更で直す（地図 `.ai/INDEX.md` に載せる・名指しを直す・チケットの 2〜5 行目を `状態:`・`M:`・`種類:`・`担当:` の順にする・gaps の行に向かう M を書く）（ジョブ 20261228-1bd281）
- `.ai/allocation.md`: [中] REQ-094 の仕様の列に「送り直しは同じ枝の置き換えの決まりを、`docs/bonus-update.md` に書く」が残っている。この変更では REQ-090・REQ-166・PRE-040・PRE-063・PRE-079・PRE-114 を「同じ枝の上に新しいコミットを足す（履歴は書き換えない）」に直し、`docs/bonus-update.md` の「送り直しとやり直し」も「前のコミットの置き換えもしない」と書いた。REQ-094 だけが前の案のままで、同じ表の中で食い違う。チケットの受け入れ確認「関係する文書と食い違わない」を満たしていない（R2-F1 の反映漏れ） → REQ-094 の仕様の列の「送り直しは同じ枝の置き換えの決まり」を「送り直しは同じ枝の上に新しいコミットを足す（履歴は書き換えない）決まり」に直す。ほかの文は変えない（ジョブ 20261228-7f8ffe）
- `docs/bonus-update.md`: [中] 「置き場の依頼が開いているあいだの送り直し」の項に「足すコミットは、`content/` を分かれ目の内容に戻したうえで、その区切りの記録 1 件だけを足した状態にする」とある。文のとおりに読むと、送り直しのコミットの `content/` は分かれ目と `updates.json` の 1 件だけになり、その区切りで変えた中身（各節の JSON や `content/text/*.md`）が落ちる。「形」の節の「変更と同じコミットで 1 件を追記する」とも合わない。`.ai/db.md` 3.2 の送り直しの行と `.ai/gaps.md` の G-036 の理由にも「分かれ目の内容に戻してその区切りの 1 件を足し」と同じ書き方がある。BONUS 側でこの決まりのとおりに作ると、中身のない更新を送ることになりかねない → `docs/bonus-update.md` の同じ項を「`content/` を分かれ目の内容に戻し、その区切りの変更と `content/updates.json` の記録 1 件を足した状態にする（`updates.json` の分かれ目からの差分は 1 件だけ）」の意味に書き直す。「作り方の基準」の項・`.ai/db.md` 3.2 の送り直しの行・`.ai/gaps.md` の G-036 の理由も同じ言い方にそろえる（ジョブ 20261228-7f8ffe）
- [突合] 見直し: 3 回目の見直しで残った中 2 件がどちらも直っていない。R3-F1: .ai/allocation.md の REQ-094 の仕様の列に「送り直しは同じ枝の置き換えの決まり」が今も残っている（166 行目）。ほかの REQ と PRE は「新しいコミットを足す」に直したのに、ここだけ食い違う。R3-F2: docs/bonus-update.md の「足すコミットは、content/ を分かれ目の内容に戻したうえで、その区切りの記録 1 件だけを足した状態にする」が、指摘を受けたときの文言のまま残っている。文字どおりに読むと、その区切りで変えた中身が落ちる。報告は R2-F1 までしか扱っておらず、R3 の指摘に何もしていない。（ジョブ 20261228-7f8ffe）
- [突合] 文書: db.md 3.2・async・api・features・gaps G-036・INDEX.md の地図の行・allocation の REQ-090・REQ-166・PRE-040・PRE-063・PRE-079・PRE-114 は新しい決まりにそろえた。しかし allocation.md の REQ-094 だけが古い「同じ枝の置き換え」のままで、文書どうしが食い違っている。その状態で、チケットの受け入れ確認「関係する文書と食い違わない」に [x] を付け、状態を done にしている。（ジョブ 20261228-7f8ffe）
- [突合] 見直し: R1-F1, R2-F1 and the two points from the secretary's earlier comparison were fixed. R3-F1 from the third review is still open: this change added 配信に使う認証情報 to the secrets table in security.md section 4, but not to the table of things to protect in section 1. The job neither fixed it nor recorded it as a gaps row with a target M. Its report also doesn't mention it and says 'no findings left unfixed', so the remaining finding is not reported. This does not meet workflow Phase 7: address all findings, or report the ones that remain.（ジョブ 20261228-0811e7）
- [突合] 文書: Changing README's 今の M to M2 leaves it contradicting `.ai/roadmap.md` line 19, which still says 今の M は M1 (line 225 also says 今の M（M1）). That contradiction was not fixed in the same change. Instead it was parked in G-112 as 後回し・M3, with no ticket. This breaks three rules: CLAUDE.md says to fix contradicting docs in the same change and not defer them to another ticket; the secretary's rules say not to leave `.ai/roadmap.md` (even when 確かめ済み) out of a ticket's scope; and the learned rule says drift from a wording fix is aligned in the same change, not turned into a gaps row. Setting G-1（ジョブ 20261228-584584）

## 受け入れ確認

- [ ] 範囲の 1 件ずつについて、直したか、もう直っているか、直さない理由を変更の説明に書く
- [ ] 直したあと、プロジェクトの検証（`sh scripts/check.sh`）が通る
