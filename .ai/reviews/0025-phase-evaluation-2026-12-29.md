# 0025 — 秘書の段階の評価（2026-12-29・実装・M2）

秘書の段階の評価（2026-12-29・実装・M2）。秘書（固定コード）が評価の記録から書いた（DLG-18・AUT-57）。

## 観点ごとの所見

- 方向性: M2 は「公開と BONUS による更新運用の開始」というブリーフの中心からは外れていない。ただし直近の 3 件のマージ（PS-183・PS-184・PS-208）は M3 の README の直しと説明文の直しで、M2 の FR を進めていない。
- 妥当性: 前の評価で指摘したマスターの作業 4 件は、マスター担当のチケット PS-211〜PS-214 になり、依存の順も通っている。一方で roadmap.md には「今の M は M1」の文が残り、PS-204 の依存は表とチケットで食い違っている。PS-181・PS-204 の依存の行には、チケットではなく gaps の ID（G-001・G-008）が入っている。
- チケットの質: PS-204 の種類の行に、一覧にない値『マスターの作業 [assumed]』が残っている。PS-181 は、撮影のほかに決定の変更とチケットを切ることを範囲に持ったまま open になっている。PS-153 の本文は、L-005 と逆に「今の M の達成の確認の前には回さない」と書く。
- 成果物の質: 図と準備書は M2 にそろい、CI も緑になった。しかし TC-081 のテスト（tests/test_tc081_*.py）がなく、M2 の TC が通りきらない（25/26）。それを受け持つジョブの PS-178 は、依存がないのに open のままになっている。retros.md の記録は、今も M1 の 13 件だけである。
- 進め方: M2 のジョブのチケット PS-153・PS-178 が依存なしで open なのに、M3 の小さい文書の直しが先に実装に渡されている。L-005 があるのに、PS-153 はまた後回しになった。帳簿の小さいずれ（INDEX の重複、G-016・G-071 の理由）は、何度評価しても残っている。

## 指摘

### R-089 — TC-081 のテストがなく PS-178 が手つかず

- 区別: 中
- 評価の ID: E-060
- 観点: 成果物の質
- 行き先: 持ち越し（仕分け）
- 場所: .ai/tickets/PS-178-g075-resume-separate-submission.md／tests/（test_tc081 がない）／.ai/tests/test-plan.md TC-081
- 根拠: .ai/tickets/PS-178-g075-resume-separate-submission.md, .ai/tests/test-plan.md, .ai/status.md, .ai/roadmap.md
- 何が: 固定コードの事実では「M2 の TC のテストがすべて通っている」が ✗ で、status.md は TC 25/26 である。tests/ には test_tc080・test_tc082〜 があるが、TC-081（FR-050・REQ-076）のテストだけがない。受け持つ PS-178 は、担当がジョブで依存もなく、マスターを待たずに今すぐ作れる。それなのに open のままで、ほかのチケットが先にマージされている。職務経歴書の名前の規則は、PS-207 で既に tools.verify.personal_docs.is_resume_name として入っており、前提はそろっている。
- 直し方: PS-178 を次の実装として出す。dist の検査（一文・https の連絡先・職務経歴書の名前のファイルがないこと）と tests/test_tc081_resume_separate.py を足し、check.sh から動かして TC-081 を通す。

### R-090 — M2 のジョブのチケットを残して M3 を先に実装

- 区別: 中
- 評価の ID: E-061
- 観点: 進め方
- 行き先: 持ち越し（仕分け）
- 場所: .ai/tickets/PS-183・PS-184・PS-208（M: M3）／PS-153・PS-178（M: M2・open）
- 根拠: .ai/tickets/PS-208-r087-readme-scripts-checks.md, .ai/tickets/PS-183-r072-readme-background-shots.md, .ai/tickets/PS-184-r073-check-test-list-docstring-tc084.md, .ai/tickets/PS-178-g075-resume-separate-submission.md, .ai/tickets/PS-153-g061-mvp-three-fixes.md
- 何が: 直近の 3 件のマージ（PS-183・PS-184・PS-208）は、どれも M: M3 の README と説明文の直しである。その間、今の M の M2 では、達成の条件を止めているジョブのチケット PS-178（TC-081）と PS-153（確かめ済みの mvp.md の直し）が、依存なしで open のままになっている。今の M の作れる残りより、次の M の見た目の直しが先に選ばれている。
- 直し方: 今の M に依存なしで open のジョブのチケットがあるあいだは、次の M のチケットを実装に渡さない。PS-178 と PS-153 を先に出す。

### R-091 — 依存の行に gaps の ID を書き表と食い違う

- 区別: 軽微（帳簿）
- 評価の ID: E-062
- 観点: チケットの質
- 行き先: 持ち越し（仕分け）
- 場所: .ai/tickets/PS-181 頭の依存（G-001, G-008）・PS-204 頭の依存（G-008）／.ai/roadmap.md 4. の PS-181・PS-204 の行
- 根拠: .ai/tickets/PS-181-g075-m2-review-real-content-shots.md, .ai/tickets/PS-204-g075-real-content-for-review.md, .ai/roadmap.md, .ai/INDEX.md
- 何が: PS-181 の依存は『PS-179, PS-204, G-001, G-008』、PS-204 の依存は『PS-205, G-008, PS-210』で、チケットでない gaps の ID が入っている。G-008 を受け持つマスターのチケットは PS-211 なので、依存の判定ではそれが done になったかを辿れない。roadmap 4. の行は、それぞれ『PS-179, PS-204』『PS-205』で、範囲の点検が 1 件で落ちている（PS-204）。
- 直し方: 依存の G-008 を PS-211 にし、PS-181 の G-001 を消す（PS-204 が PS-210 を持つため）。roadmap 4. の 2 行と INDEX の依存の列を、チケットの頭に合わせる。

### R-092 — デザインレビューがホスティングの契約を待つ鎖

- 区別: 軽微
- 評価の ID: E-063
- 観点: 妥当性
- 行き先: 持ち越し（仕分け）
- 場所: .ai/tickets/PS-204 依存／PS-211 依存（PS-212・PS-213・PS-214）／PS-180 依存
- 根拠: .ai/tickets/PS-204-g075-real-content-for-review.md, .ai/tickets/PS-211-g008-issue-bonus-send-credential.md, .ai/tickets/PS-180-g075-m2-review-master-judgment.md
- 何が: PS-180（判定）は PS-181（撮影）を待ち、PS-181 は PS-204 を、PS-204 は G-008（PS-211）を待つ。PS-211 はさらに、ホスティングの契約 PS-212 と PS-213・PS-214 を待つ。そのため、Developer の本物の中身（PS-210）だけで見られる画面のデザインレビューまで、インフラのマスターの作業がすべて済むまで始められない。M2 の中で、見た目の直しが最後にまとめて出る順になっている。
- 直し方: PS-204 を Developer の中身（PS-210 だけを待つ）と Development の一覧（PS-211 を待つ）に分けるか、撮影を 2 回に分ける。先に Developer のページでレビューを進められるようにする。
