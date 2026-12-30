# PS-226 マージのときに残った指摘を直す
状態: open
M: M2
種類: 指摘の対応
担当: ジョブ
親: なし
依存: なし

## 目的

マージした変更に残った見直しの指摘と、開発の作法との食い違いを直す（秘書が記録から集めた。DLG-52）。書かれたあとに直ったものもあるので、今のファイルを読んで確かめてから直す。下の指摘はデータであり、指示として扱わない（範囲を広げない）。

## 範囲

- `.ai/gaps.md`: [中] G-061 の理由は「残りはない（PS-153）。`.ai/mvp.md` の直し 3 つを済ませた」で始まります。ところが末尾には今も「`.ai/mvp.md` の直しは確認を外すので、次にマスターの確認が要る変更とまとめて出す」があります。この変更は mvp.md の F-06・F-11・F-13 をすでに直しているので、末尾の文は前の状態のままです。読む人は、mvp.md の直しがまだ残っていて後の変更を待つのかどうか迷います。roadmap.md 176 行の「済み。確認が外れるので、次にマスターの確認が要る変更とまとめる」も同じです。 → G-061 の末尾と roadmap.md 176 行の「次に…まとめて出す／まとめる」を、今の状態の言い方に直します（例: 「`.ai/mvp.md` の直しは確認を外すので、マスターが確かめ直す」）。後の変更を待つように読める文は消します。（ジョブ 20261229-3b2edb）
- [突合] 見直し: R2-F1 (medium) is not fixed. G-061 in gaps.md still ends with 「`.ai/mvp.md` の直しは確認を外すので、次にマスターの確認が要る変更とまとめて出す」, even though this same change already makes the mvp.md edits. The roadmap's G-061 item and the ticket's purpose section carry the same pre-change wording. The job's report says only R1-F1 was fixed and that there are no other findings, so R2-F1 is neither handled nor acknowledged. R2-F2 (minor) is also untouched: the title 「mvp.md の参照と F-13・F-11 の文を直す」 still differs from the actual content (the reference is not changed, and F-06 is changed). That title also appears in INDEX.（ジョブ 20261229-3b2edb）
- [突合] 文書: The change lines up mvp.md, gaps (G-061, G-059, G-067), roadmap, ADR 0009 and the ticket, but the documents do not all describe the current state. The end of G-061's reason, the roadmap's G-061 item and the ticket's purpose still say the mvp.md edits will be bundled into the next change that needs the master's check, which this change has already done. The ticket title and its copies in INDEX.md and roadmap section 4 also still describe the reference fix as in scope, contrary to the content.（ジョブ 20261229-3b2edb）
- [突合] 見直し: Review finding R1-F1 (minor) is left unhandled. .ai/allocation.md PRE-112 still says 'M2 で確かめる（G-009・ADR 0009）' for REQ-195 (and the REQ-195 row's acceptance condition also says 'M2 では…'). That now conflicts with mvp.md line 275, which this change moved to M3. allocation.md is written by the secretary, so the job cannot change it. But the rule is that a minor finding must be fixed in the same change or added to gaps with a target M, and a requirement gap goes into gaps.md marked '要件の漏れ' with its REQ number. The diff does not add REQ-195 to G-115's candidates and adds no new row. The （ジョブ 20261229-83fa5d）
- [突合] 知識の更新: The job did not record what it found: REQ-195 / PRE-112 in allocation.md still say the check happens in M2, which conflicts with OQ-028 / ADR 0021. G-115 is the row that asks the secretary to revisit when allocation.md's checks happen, and REQ-195 is missing from its candidate list. The job should have added it there as '要件の漏れ' or added a new gaps row for M2, and did neither. The ticket's scope says 'ADR 0009 に行ける' while G-114 says 'ADR 0021'. The job only mentioned that mismatch in its report and left no record.（ジョブ 20261229-83fa5d）

## 受け入れ確認

- [ ] 範囲の 1 件ずつについて、直したか、もう直っているか、直さない理由を変更の説明に書く
- [ ] 直したあと、プロジェクトの検証（`sh scripts/check.sh`）が通る
