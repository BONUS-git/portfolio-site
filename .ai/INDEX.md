# 地図（INDEX）

読む順の入り口（CLAUDE.md の「読む順」）。知りたいこと → 図 → 文書の節の順に引く。`.ai/` のファイルと、`.ai/` の外の確かめの台本・
テスト・偽のファイルを 1 ファイル 1 行で、種類ごとの節に載せる。図の列は、その行の中身を描く図（`.ai/diagrams/`）のパスで、描く図がない行は「なし」。

## 足し方

- 新しいファイルを `.ai/` に足す変更で、同じ種類の節の表に 1 行足す（パスはバッククォートで囲み、.ai/ から書く）。
  バッククォートで名指すのは、レポジトリにあるパスだけにする
  - ADR（adr/NNNN-題.md）→「決めたこと（ADR）」
  - 段階の評価（reviews/NNNN-題.md）→「段階の評価」
  - チケット（tickets/PS-NNN-題.md）→「チケット」。行には状態（`open`・`done`）を写さない。状態はチケットのファイルの
    `状態:` の行で見る（チケットを閉じる変更は、この表を直さない）
  - 図（diagrams/種類-名前.md）→「図」。同じ変更で、その図が描く行の図の列を「なし」から図のパスに書き換える
  - デザインのモックの案やファイル（design/ の下）→「デザイン」
  - そのほかの文書（`.ai/README.md` の表にある文書）→ いちばん近い節。合う節がなければ節を足す
  - docs/ の下の手順の文書 →「運用の手順」
  - `.ai/` の外の確かめの台本（scripts/check.sh）・テスト（tests/ の下）・偽のファイル（tests/fixtures/ の下）→
    「確かめの台本とテスト」（パスはレポジトリの根から書く）
- 消したファイルや名前を変えたファイルは、同じ変更で行を消すか直す

## まだないもの

まだレポジトリにないので、表には載せず、パスもバッククォートで名指さない。作った変更で、その節に行を足す。

今はない（予定して名指すものがない）。

## 入り口

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| どの文書のどの節を引くか | なし | `.ai/INDEX.md` | この地図（読む順の入り口） |
| `.ai/` にどの文書を置くか | なし | `.ai/README.md` | `.ai/` の文書の一覧と段階の順 |

## 構想と MVP

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| マスターの構想の原文 | なし | `.ai/brief.md` | マスターの構想の原文（変えない） |
| M1 で作るもの・入れないもの | `.ai/diagrams/usecase-site.md` | `.ai/mvp.md`（中心の体験・M1 に入れる機能 F-01〜F-13・入れない機能） | MVP の定義 |
| 要件ごとの向かう M・仕様・受け入れ条件・前提 | なし | `.ai/allocation.md` | なし |
| M ごとの FR・M1 の段の順と依存と受け入れ条件・M2 の範囲・段階どうしの依存 | `.ai/diagrams/usecase-site.md` | `.ai/roadmap.md`（1. M の一覧・2. M1 の段・3. M2・4. チケットと TC・5. 段階の依存） | 開発ロードマップ |
| ブリーフの見出しが M1 のどの F か「入れない」か | なし | `.ai/brief-map.md`（対応の表） | ブリーフの対応（見出し 39 件 → F か入れないと理由） |
| 機能要件 FR-NNN・非機能要件 NFR-NNN と、F から FR を引く対応 | なし | `.ai/requirements.md`（1. 機能要件・2. 非機能要件・3. F と FR の対応） | プロダクト要求仕様書（FR-001〜FR-058・NFR-001〜NFR-019） |
| F ごとの FR と優先（M1 か その後）・M1 の F の順と理由・M1 の外の機能と G | なし | `.ai/features.md`（1. 機能一覧・2. 最初に動かす最小の範囲（M1）・3. その後（M2 以降）） | 機能一覧と優先順位 |

## マスターに聞くこと

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| マスターに聞くこと・決まったこと | なし | `.ai/open-questions.md`（一覧・本文 OQ-NNN） | 未確定事項（OQ）の一覧と本文 |

## 仕分けと持ち越し

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| 今決めること・あとに回すことの仕分け | なし | `.ai/triage.md`（最新の回が上） | 仕分けの結果（秘書の仕分けのジョブが書く） |
| 持ち越し・暫定と向かう M | なし | `.ai/gaps.md` | 持ち越しの一覧（G-NNN） |

## 進捗

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| 実装済み・未実装・暫定対応と達成の事実 | なし | `.ai/status.md`（達成の事実・暫定対応） | 進捗の写し（秘書がマージのたびに書く。変えない） |
| 開発中の失敗・根本原因・気づけなかった理由・再発防止 | なし | `.ai/retros.md`（足し方・ほかの失敗の記録がない理由・記録・M2 の記録） | 振り返り（失敗の記録） |

## 設計

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| M1 の部品・データの流れ・置き場と技術選定（各項目の根拠の ADR・`[assumed]` の既定と理由） | `.ai/diagrams/component-site.md` | `.ai/architecture.md`（1. 前提・2. 構成・3. 技術選定・4. あとで決めるもの） | システムアーキテクチャと技術選定 |
| 外に開く API の有無・データ／生成／定時・バッチの層の責務と境界の入出力・FR-001〜FR-041 を受け持つ層 | `.ai/diagrams/component-site.md` | `.ai/api.md`（2. 外に開く API・3. 層ごとの責務・4. FR と受け持つ層） | API 設計方針 |
| DB サーバーを持たない理由と置き場・データの種類ごとの作る・保つ・消す（受け持つ FR・git の履歴の扱い） | `.ai/diagrams/component-site.md` | `.ai/db.md`（2. DB サーバーを持たない・3. データの種類ごとのライフサイクル・4. あとで決めるもの） | DB 設計方針とデータのライフサイクル |
| 出来事で動く処理（公開前検証・ビルド・送るたびの実行）ごとの FR・きっかけ・入出力・冪等性・失敗とやり直し・時刻で動く処理を置かない理由 | `.ai/diagrams/component-site.md` | `.ai/async.md`（2. 処理の一覧と置かない処理・3. 処理ごとの設計・4. あとで決めるもの） | 非同期処理の設計 |
| 開発・検証環境のスタックと版の固定・手元と CI での検証・IaC の設計（適用しない）・マスターが用意する道具と確かめ方 | なし | `.ai/environment.md`（1. 前提・2. スタック・3. ローカルでの生成と検証・4. CI の計画・5. IaC の設計・マスターが用意するもの） | 開発・検証環境の構築計画 |
| デプロイに要るサーバーの側の 11 項目の状態と根拠（実際の値は書かない） | なし | `.ai/deploy/readiness.md`（読み方・準備の表・費用の見込み・費用の前提） | デプロイの準備書（確かめた M: M2。PS-219。TC-107） |
| 準備書の表の形の点検（確かめた M の行・4 列・状態の 4 つの値・根拠の番号） | なし | `tests/test_tc107_readiness_table.py` | テスト（TC-107。PS-219） |
| 守るデータの種類・個人情報と実在の人・団体を載せない守り・認証と権限・秘密の値の名前・モデレーションの有無・公開と変更の関門の固定の点検 S-01〜S-23 | `.ai/diagrams/component-site.md` | `.ai/security.md`（1. 守るもの・2. 個人情報と実在の人・団体を載せない守り・3. 認証と権限・4. 秘密の値・5. モデレーション・6. 判断を LLM の裁量にしない方針・7. あとで決めるもの） | セキュリティ設計 |

## 決めたこと（ADR）

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| ADR の書き方 | なし | `.ai/adr/README.md` | ADR の書き方と形 |
| 拒否の一覧（実在の顧客名）の置き場 | `.ai/diagrams/component-site.md` | `.ai/adr/0020-deny-list-outside-repo-ps138.md`（決定・影響） | ADR 0020 拒否の一覧はレポジトリの外に置く（ADR 0001 を置き換え） |
| 置き換えた前の拒否の一覧の置き場の決定（経路を後の決定に任せていた版） | なし | `.ai/adr/0001-deny-list-outside-repo.md` | ADR 0001 拒否の一覧はレポジトリの外に置く（置き換え（→ 0020）） |
| 置き換えた前の構成の決定（処理系の名前を決めていなかった版） | なし | `.ai/adr/0002-static-web-site-architecture.md` | ADR 0002 Web の静的サイトを外の依存のない生成で作る（置き換え（→ 0005）） |
| 置き換えた前の構成の決定（CI の `python3` を M1-2 の前提にしていた版） | なし | `.ai/adr/0005-static-site-python-stdlib.md` | ADR 0005 Web の静的サイトを Python 3.12 の標準ライブラリで作る（置き換え（→ 0008）） |
| 置き換えた前の F-10 の外待ちの決定（OQ-007・OQ-009 が要回答だったときの参照の版） | なし | `.ai/adr/0003-external-waits-outside-m1-done.md` | ADR 0003 F-10 の外待ちを M1 の完了にかけない（置き換え（→ 0006）。0006 は置き換え（→ 0009）） |
| 置き換えた前の更新の方式の決定（OQ-007 の暫定と ADR 0002 を参照していた版） | なし | `.ai/adr/0004-update-by-commit-to-repo.md` | ADR 0004 公開用データの更新はレポジトリへのコミットで行う（置き換え（→ 0007）） |
| 端末と部品の構成と主な技術（処理系と版の固定）・モックの画面との対応・`content/` に置くもの | `.ai/diagrams/component-site.md` | `.ai/adr/0019-static-site-python-3-14-check-build-ps152.md`（決定の端末・部品・技術） | ADR 0019 静的サイトの Python 3.14 構成とビルドの確かめ |
| 置き換えた前の端末と部品の構成の決定（前提に置き換えた ADR 0007 と ADR 0008 の言い方が残っていた版） | なし | `.ai/adr/0013-static-site-python-3-14-check-build.md` | ADR 0013（置き換え（→ 0019）） |
| 置き換えた前の端末と部品の構成の決定（処理系が Python 3.12 系だった版） | なし | `.ai/adr/0012-static-site-python-stdlib-check-build.md` | ADR 0012（置き換え（→ 0013）） |
| 置き換えた前の端末と部品の構成の決定（ビルドの入口が `scripts/build.sh` だった版） | なし | `.ai/adr/0008-static-site-python-stdlib.md` | ADR 0008（置き換え（→ 0011）） |
| 置き換えた前の端末と部品の構成の決定（確かめの入口 `scripts/build.sh` を置かず、CI の build の段を飛ばした版） | なし | `.ai/adr/0011-static-site-python-stdlib-build-site.md` | ADR 0011（置き換え（→ 0012）。0012 は置き換え（→ 0013）。0013 は置き換え（→ 0019）） |
| ビルドの確かめの置き場（ubuntu の `check.sh`・macOS の `build` の段・CI で確かめないもの）と処理系の選び方 | なし | `.ai/adr/0019-static-site-python-3-14-check-build-ps152.md`（決定の「ビルドの確かめの置き場」「処理系の選び方」） | ADR 0019・`.ai/environment.md` 4. |
| F-10 の外待ち（BONUS 側の生成・送る用の認証情報）と公開の作業の外待ち（ホスティングの契約・本物の拒否の一覧の登録・本番の URL・`CHECK_PR_BASE` を渡す設定）が M1 の完了にかかるか | `.ai/diagrams/usecase-site.md` | `.ai/adr/0021-publish-external-waits-to-m3.md`（決定・影響） | ADR 0021 デプロイ前提の外待ちを M3 に向ける（0009 を置き換え） |
| 置き換えた前の公開の作業の外待ちの決定（M2 に向けていた版） | なし | `.ai/adr/0009-publish-external-waits-to-m2.md` | ADR 0009 公開の作業の外待ちを M2 に向ける（置き換え（→ 0021）） |
| Developer の連絡先をどんな形で載せるか（`contacts`・`https://` のリンクだけ・メールと電話は載せない） | なし | `.ai/adr/0017-developer-contact-https-links-ps131.md`（決定・影響） | ADR 0017 Developer の連絡先は https のリンクだけにする（ADR 0010 を置き換え） |
| 拒否の一覧を変えたときの照合のやり直しと、落ちたときの公開の取り下げ | なし | `.ai/adr/0018-recheck-on-deny-list-change.md`（決定） | ADR 0018 拒否の一覧を変えたら手で照合し直し、落ちたら公開を下げる（G-037。OQ-027） |
| 置き換えた前の連絡先の決定（影響の受け持ちが取り下げた PS-116 だった版） | なし | `.ai/adr/0010-developer-contact-https-links-only.md` | ADR 0010（置き換え（→ 0017）） |
| ビルドの入口（本物の `scripts/build-site.sh`・確かめの `scripts/build.sh`。確認の環境の決まった形が macOS で `build.sh` を動かす） | なし | `.ai/adr/0019-static-site-python-3-14-check-build-ps152.md`（決定・影響） | ADR 0019 静的サイトの Python 3.14 構成とビルドの確かめ（ADR 0013 を置き換え） |
| 置き換えた前の外待ちの決定（F-10 の外待ちだけを M2 に向けていた版） | なし | `.ai/adr/0006-external-waits-outside-m1-done.md` | ADR 0006 F-10 の外待ちを M1 の完了にかけない（置き換え（→ 0009）） |
| BONUS からの更新の方式・非公開の受け取りの置き場・送る用の認証情報の範囲・公開前検証を動かす場所 | `.ai/diagrams/component-site.md` | `.ai/adr/0014-update-via-private-intake.md`（決定・理由の比べの表・影響） | ADR 0014 公開用データの更新は非公開の置き場で受けて移す（ADR 0007 を置き換え） |
| IaC の細部（宣言のファイルの置き場 `infra/`・道具の選定の条件・適用する者と場所） | なし | `.ai/adr/0015-iac-declarations-in-infra-dir.md`（決定・影響） | ADR 0015 配信の設定は infra/ の宣言のファイルで持つ |
| 載せてはいけない値が履歴に入ったときの扱い（個人情報と拒否の語だけ履歴を書き換える・`updates.json` は例外なし） | なし | `.ai/adr/0016-history-rewrite-personal-and-deny-only.md`（決定・理由・影響） | ADR 0016 載せてはいけない値の履歴は個人情報と拒否の語だけ書き換える |
| 置き換えた前の更新の方式の決定（承認の前の更新が公開レポジトリで読めた版） | なし | `.ai/adr/0007-update-by-commit-to-repo.md` | ADR 0007 公開用データの更新はレポジトリへのコミットで行う（置き換え（→ 0014）） |

## デザイン

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| デザインの意図・方針・合意した見た目 | なし | `.ai/design/notes.md`（2. マスターの指示から決まる方針・6. 合意した見た目の選択・7. 制約とアクセシビリティ） | デザインのモックの意図と方針 |
| Overview の画面 | `.ai/diagrams/usecase-site.md` | `.ai/design/mock/ac-timeline/index.html` | モック（Overview） |
| Development の画面 | `.ai/diagrams/usecase-site.md` | `.ai/design/mock/ac-timeline/development.html` | モック（Development） |
| Metrics の画面 | `.ai/diagrams/usecase-site.md` | `.ai/design/mock/ac-timeline/metrics.html` | モック（Metrics） |
| Architecture の画面 | `.ai/diagrams/usecase-site.md` | `.ai/design/mock/ac-timeline/architecture.html` | モック（Architecture） |
| Developer の画面 | `.ai/diagrams/usecase-site.md` | `.ai/design/mock/ac-timeline/developer.html` | モック（Developer） |
| 更新履歴の画面 | `.ai/diagrams/usecase-site.md` | `.ai/design/mock/ac-timeline/updates.html` | モック（更新履歴） |
| モックの見た目の定義 | なし | `.ai/design/mock/ac-timeline/style.css` | モックの共通のスタイルシート |
| マスターが添えた画像 | なし | `.ai/design/mock/master-images/20261211-948c3381-01.jpg` | マスターの指示に添えられた画像（背景。マスターが画像の生成 AI で作り、本番でも使う。OQ-008） |
| 生成したページとモックの比べ（ページ × PC・スマートフォン）・M2 のデザインレビューの観点と直しの指示 | なし | `.ai/design/compare.md`（読み方・全ページに共通の違い・比べ・M2 のデザインレビュー（観点・直しの指示）） | モックとの比べの表（PS-081。「撮った」は全行 `済み`。TC-061・TC-039）・M2 のデザインレビューの観点の表（REQ-141 の行を含む。PS-188）と直しの指示の表の枠（PS-179。判定はマスター。TC-082・TC-083） |
| 比べのスクリーンショットの置き場と撮り方 | なし | `.ai/design/shots/README.md` | スクリーンショットの置き場と撮り方（PS-081。12 枚は PS-097 の `shoot` で撮った。G-059） |
| 比べのスクリーンショット 12 枚（6 ページ × PC・スマートフォン） | なし | `.ai/design/shots/`（`<slug>-pc.png`・`<slug>-sp.png`。slug は `overview`・`development`・`metrics`・`architecture`・`developer`・`updates`） | 秘書が撮った画面（PS-097。TC-039） |

## 図

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| 誰が何をするか・公開用データの一方向の流れと公開の境界・ユースケースと F と画面 | `.ai/diagrams/usecase-site.md` | `.ai/diagrams/usecase-site.md`（読み方・ユースケースと F と画面） | ユースケース図（FR-003〜FR-033, FR-035〜FR-039, FR-041・ADR 0019・0021・0014・確かめた M: M1） |
| 部品と置き場・更新の経路・公開前検証を動かす 3 か所・拒否の一覧の受け渡し | `.ai/diagrams/component-site.md` | `.ai/diagrams/component-site.md`（読み方・部品と F と ADR） | コンポーネント図（FR-001〜FR-033, FR-035〜FR-039, FR-041・ADR 0019・0014・0020・0021・確かめた M: M1） |
| M1 の主な流れ（版の点検 → 公開前検証 → ページの生成 → ビルドの結果の検査 → 閲覧）と失敗の分かれ | `.ai/diagrams/sequence-m1-build-view.md` | `.ai/diagrams/sequence-m1-build-view.md`（読み方・図で決めた細部） | シーケンス図（ビルドと閲覧。ADR 0019・0020・確かめた M: M1） |
| 更新の受け取り（作業の枝 → 公開用データの置き場の外の点検 → 公開前検証 → マスターの差分の確認）と失敗の分かれ | `.ai/diagrams/sequence-m1-update-receive.md` | `.ai/diagrams/sequence-m1-update-receive.md`（読み方・図で決めた細部） | シーケンス図（更新の受け取り。FR-015・FR-016・FR-029・FR-030〜FR-033・FR-037・ADR 0014・0021・0020・0019・確かめた M: M1） |
| M2 の BONUS の送りとマスターの承認（収集・生成 → 検証の 1 → 置き場 → 承認 → 公開レポジトリ → 検証の 2 → 主の枝 → 検証の 3 → 配信） | `.ai/diagrams/sequence-m2-bonus-send-approve.md` | `.ai/diagrams/sequence-m2-bonus-send-approve.md`（読み方・図で決めた細部） | シーケンス図（送りと承認。FR-034・FR-040・FR-016・FR-030・ADR 0014・0021・0020・確かめた M: M2） |
| M2 のページの構成と共有（6 ページ・同じナビ・Overview と Developer の導線・職務経歴書を置かない） | `.ai/diagrams/flow-m2-site-pages.md` | `.ai/diagrams/flow-m2-site-pages.md`（読み方・図で決めた細部） | フロー図（ページの構成。FR-048・FR-049・FR-050・FR-036・ADR 0019・0017・確かめた M: M2） |
| M2 の Metrics の指標と値の出どころ（指標の ID → 5 つの欄と測定区分 → C7 → カード） | `.ai/diagrams/flow-m2-metrics-indicators.md` | `.ai/diagrams/flow-m2-metrics-indicators.md`（読み方・図で決めた細部） | フロー図（Metrics の指標。FR-042〜FR-047・ADR 0019・0014・確かめた M: M2） |
| M2 の Development の履歴の種類と整合（4 つの種類と札・`resolution`・`project` の参照・`progress`・`next`・更新の記録） | `.ai/diagrams/flow-m2-development-history.md` | `.ai/diagrams/flow-m2-development-history.md`（読み方・図で決めた細部） | フロー図（Development の履歴。FR-058・FR-020・FR-021・ADR 0019・0014・確かめた M: M2） |
| M2 のデザインレビュー（点検 → 本物の中身で撮る → 観点の表 → 直しの指示 → 撮り直し → 済み） | `.ai/diagrams/flow-m2-design-review.md` | `.ai/diagrams/flow-m2-design-review.md`（読み方・図で決めた細部） | フロー図（デザインレビュー。FR-051〜FR-054・ADR 0019・確かめた M: M2） |

## 運用の手順

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| BONUS 側の更新の手順（置き場・形・集める範囲と履歴の種類・過ぎた予定・Metrics の更新の記録・検査の動かし方・作業の枝と取り込みの依頼・送り直しとやり直し・マスターが確かめる項目と範囲・載せてはいけない値が入ったとき） | `.ai/diagrams/sequence-m1-update-receive.md` | `docs/bonus-update.md` | 手順の文書（PS-080・PS-140・PS-218。G-036。FR-033・FR-016。ADR 0014。非公開の受け取りの置き場の経路で書かれている。PS-169） |

## 確かめの台本とテスト

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| 確かめの入り口と固定の点検（S-01・S-02・S-15・S-16・S-17・S-22・S-23・デザインの点検。`scripts/checks/` の点検（S-24〜S-27）を名前の順に動かす。自己テスト S-03・S-18 を動かす） | なし | `scripts/check.sh` | 確かめの台本（`.ai/security.md` 6.） |
| モックの点検 S-24（`<script`・`on*=`・`javascript:`・外への読み込み・記号リンクがない。`scripts/check.sh` の `scripts/checks/` の段） | なし | `scripts/checks/mock-safety.sh` | コード（TC-074。PS-135・G-018） |
| CSS の見た目の規則の点検（影・グラデーションの文字・4px を超える角丸・カスタムプロパティの外の色・稼働中の点のほかの `animation` がない。`scripts/checks/` の段） | なし | `scripts/checks/css-rules.sh` | コード（TC-087。PS-188・G-076） |
| 余白の段の点検（`margin`・`padding`・`gap` の px の直書き 7px 以上が 8・12・16・24・32・48 の中・`:root` の `--s1`〜`--s7` が 4〜48px の段。`scripts/checks/` の段） | なし | `scripts/checks/spacing-scale.sh` | コード（TC-090。PS-189・G-076） |
| モックの点検の通る形と失敗する形 | なし | `tests/test_tc074_mock_safety.py` | テスト（TC-074。PS-135） |
| `infra/` の置き場の説明（宣言のファイルは道具が決まってから。G-093） | なし | `infra/README.md` | 説明の文書（PS-172。ADR 0015。G-091） |
| `infra/` の点検 S-25（秘密の値・絶対パス・ドメイン・アカウントの ID・状態・鍵・隠しのファイル・記号リンクがない。`scripts/checks/` の段） | なし | `scripts/checks/infra-safety.sh` | コード（TC-099。PS-172・G-091。`.ai/security.md` 6.） |
| `infra/` の点検の通る形と失敗する形 | なし | `tests/test_tc099_infra_safety.py` | テスト（TC-099。PS-172） |
| 生成したサイトの点検 S-26（操作の経路と検索の受け口・スクリプト・内部の接続先・外への読み込みがない。入口 `tools/verify/dist_control.py`。`scripts/checks/` の段） | なし | `scripts/checks/no-control-or-search.sh` | コード（TC-094。PS-193・G-077。`.ai/security.md` 6.） |
| 職務経歴書のファイルをレポジトリに置かない点検 S-27（追跡中と無視されていない未追跡のファイルの名前を照らす。入口 `tools/verify/personal_docs.py`。`scripts/checks/` の段） | なし | `scripts/checks/no-personal-docs.sh` | コード（TC-106。PS-207・R-075。`.ai/security.md` 6.） |
| 操作の経路と検索の受け口を持たない出力の通る形と失敗する形 | なし | `tests/test_tc094_no_control_or_search.py` | テスト（TC-094。PS-193） |
| 職務経歴書の名前の点検 S-27 の通る形と失敗する形 | なし | `tests/test_tc106_resume_not_in_repo.py` | テスト（TC-106。PS-207） |
| 空の文書と図の点検の通る形と失敗する形 | なし | `tests/test_tc086_doc_and_diagram_checks.py` | テスト（TC-086。PS-146） |
| 進め方の要件の文書の点検（gaps の M2 の行の整理・OQ の書き方・roadmap 3. の M2 の枠・ブリーフ 10. の追跡の表。入口 `python3 -m tests.check_process_docs`） | なし | `tests/check_process_docs.py` | コード（TC-095〜TC-098。PS-194） |
| 進め方の要件の文書の点検の通る形と失敗する形 | なし | `tests/test_tc095_gaps_triage.py`・`tests/test_tc096_open_questions_form.py`・`tests/test_tc097_m2_done_frame.py`・`tests/test_tc098_brief_acceptance_trace.py` | テスト（TC-095〜TC-098。PS-194） |
| デザインの点検（モックのファイルとダークテーマ・合意の記述・比べの表・背景の画像のバイト・生成したページの幅の定義。⑤ の直後の固定の点検） | なし | `tests/check_design.py` | コード（TC-001・TC-105・TC-002・TC-061・TC-040・TC-039・TC-063・TC-064・TC-082・TC-083。PS-081・PS-093・PS-097・PS-179・PS-173） |
| デザインの点検の通る形と失敗する形 | なし | `tests/test_tc001_mock_files.py`・`tests/test_tc105_mock_screens.py`・`tests/test_tc002_mock_agreement.py`・`tests/test_tc061_compare_shape.py`・`tests/test_tc039_compare_rows.py`・`tests/test_tc040_responsive_pages.py`・`tests/test_tc063_background_parts.py`・`tests/test_tc064_background_required.py`・`tests/test_tc065_shots_once_placed.py`・`tests/test_tc082_m2_review_viewpoints.py`・`tests/test_tc083_m2_revision_rows.py` | テスト（TC-001・TC-105・TC-002・TC-061・TC-039・TC-040・TC-063・TC-064・TC-065・TC-082・TC-083。PS-081・PS-093・PS-097・PS-179・PS-173） |
| レポジトリ全体の点検 S-16（C1・C4 の絶対パスの規則をかける。受け口・転送の設定のファイル名を断る） | なし | `tools/verify/repo_scan.py` | コード（PS-033。G-038。`.ai/api.md` 3.2） |
| S-16 の通る形と失敗する形 | なし | `tests/test_tc046_repo_wide_credentials.py`・`tests/test_tc047_repo_wide_home_paths.py`・`tests/test_tc043_dist_boundary.py`（受け口の設定のファイル名）・`tests/test_tc067_repo_scan_names.py`（名前の扱い。PS-111） | テスト（TC-046・TC-047・TC-043・TC-067。PS-033・PS-082・PS-111） |
| `content/` の外の点検 S-15 の通る形と失敗する形・段の順 | `.ai/diagrams/sequence-m1-update-receive.md` | `tests/test_tc036_outside_content_check.py`・`tests/test_tc037_outside_check_order.py` | テスト（TC-036・TC-037。PS-079） |
| 手順の文書の点検（S-22。`scripts/check.sh` の固定の点検の段。節の見出しと必須の語・認証情報・絶対パス・ホスト名・URL） | なし | `tests/check_bonus_doc.py` | コード（TC-038・TC-019・TC-072・TC-073・TC-085。PS-080・PS-134・PS-140・PS-169） |
| 手順の文書の点検の通る形と失敗する形 | なし | `tests/test_tc038_bonus_update_doc.py`・`tests/test_tc019_master_review_doc.py` | テスト（TC-038・TC-019。PS-080） |
| 費用の見込みの点検（節の見出し・3 つの費用の月額と前提・案 A・BONUS 側の費用を入れない旨・実在の名前の形） | なし | `tests/check_cost_doc.py` | コード（TC-044・TC-045。PS-083） |
| 費用の見込みの点検の通る形と失敗する形 | なし | `tests/test_tc044_cost_estimate.py`・`tests/test_tc045_cost_premise.py` | テスト（TC-044・TC-045。PS-083） |
| 更新の受け取りの一続き（通る更新は履歴と最終更新日時に出る・通らない更新は反映されず `dist/` が残らない） | `.ai/diagrams/sequence-m1-update-receive.md` | `tests/test_tc035_receive_flow.py` | テスト（TC-035。PS-080） |
| 拒否の一覧の点検の通る形と失敗する形 | なし | `tests/check-deny-list.test.sh` | テスト（S-03。TC-048。結果は `test-results/tc-048-check-list.xml`） |
| 環境の計画の表の点検の通る形と失敗する形 | なし | `tests/check-environment.test.sh` | テスト（S-18。TC-051・TC-052。結果は test-results/tc-051-052-check-environment.xml） |
| M1 の FR ごとのテスト項目（TC）と受け持つチケット | なし | `.ai/tests/test-plan.md`（テスト項目・TC を置かないもの・マスターの答えで変わる TC） | テスト項目書（FR-001〜FR-033, FR-035〜FR-039, FR-041） |
| 偽の拒否の一覧 | なし | `tests/fixtures/deny-list.fake.txt` | 偽のファイル（S-02。ADR 0020） |
| 環境の計画の表の通る例 | なし | `tests/fixtures/environment.pass.md` | 偽のファイル（S-18） |
| 環境の計画の表の落ちる例（データの行の列が足りない） | なし | `tests/fixtures/environment.short-columns.md` | 偽のファイル（S-18） |
| 環境の計画の表の落ちる例（節が最後でない） | なし | `tests/fixtures/environment.not-last.md` | 偽のファイル（S-18） |
| 環境の計画の表の落ちる例（場所の値が違う） | なし | `tests/fixtures/environment.bad-place.md` | 偽のファイル（S-18） |
| 環境の計画の表の落ちる例（見出しの行が違う） | なし | `tests/fixtures/environment.bad-header.md` | 偽のファイル（S-18） |
| 環境の計画の表の落ちる例（データの行がない） | なし | `tests/fixtures/environment.no-rows.md` | 偽のファイル（S-18） |
| 環境の計画の表の落ちる例（確かめ方が `--version` でない） | なし | `tests/fixtures/environment.no-version.md` | 偽のファイル（S-18） |
| 環境の計画の表の落ちる例（待つチケットの形が違う） | なし | `tests/fixtures/environment.bad-ticket.md` | 偽のファイル（S-18） |
| 処理系の版の点検（Python のコードの前に動く） | なし | `scripts/check-python-version.sh` | 確かめの台本（S-19。TC-049。ADR 0019） |
| 処理系の版の固定 | なし | `.python-version` | 版の固定（`3.14` の 1 行。ADR 0019） |
| Python のテストの台本（JUnit XML を `test-results/` に） | なし | `tests/run_tests.py` | テストの台本（TC-053） |
| テストの共通の部品 | なし | `tests/support.py` | テストの部品 |
| `content/` の 6 つの JSON と本文の存在 | なし | `tests/test_tc003_content_files.py` | テスト（TC-003） |
| `content/` が型に合う | なし | `tests/test_tc004_schema_matches.py` | テスト（TC-004） |
| 型に合わないデータの失敗と通る形 | なし | `tests/test_tc005_schema_failures.py` | テスト（TC-005） |
| fixture が架空だけで、fixture と本物の `content/` に私生活・金額・名前の由来・絶対パスの語・連絡先や個人の欄がない（本物の Development に URL の欄もない） | なし | `tests/test_tc006_fictitious.py` | テスト（TC-006。S-20） |
| 架空のサンプルの固定の木（テストが架空の値・件数・添字を確かめる。8 ファイル） | なし | `tests/fixtures/sample-content/`（`overview.json`・`development.json`・`metrics.json`・`architecture.json`・`developer.json`・`updates.json`・`text/overview-concept.md`・`text/architecture-summary.md`） | fixture（FR-005。ADR 0019） |
| 版の点検の通る形と失敗する形 | なし | `tests/test_tc049_python_version.py` | テスト（TC-049） |
| テストの台本の終了の値と JUnit XML | なし | `tests/test_tc053_runner.py` | テスト（TC-053） |

## 公開用データと検査の部品

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| 型の検査（JSON Schema の部分集合。標準ライブラリだけ） | なし | `tools/verify/schema.py` | コード（入口から使う。`.ai/api.md` 3.2） |
| 公開前検証の入口 `python3 -m tools.verify content` | なし | `tools/verify/__main__.py` | コード（PS-069。`.ai/api.md` 3.2） |
| 本文のパス・指標の ID・`development.json` の中の参照の検査 | なし | `tools/verify/refs.py` | コード（PS-069・PS-074。S-11。`.ai/db.md` 3.1） |
| `content/` に置けるものの点検（知らないファイル・記号リンクを断る） | なし | `tools/verify/layout.py` | コード（PS-095。S-11。`.ai/api.md` 3.2） |
| `content/` の知らないファイルと記号リンクのテスト | なし | `tests/test_tc059_content_unknown_files.py` | テスト（TC-059。PS-095） |
| スキーマで落ちた JSON の C1〜C6 のテスト | なし | `tests/test_tc066_schema_failed_texts.py` | テスト（TC-066。PS-110） |
| ビルドの入口の形のテスト（`build-site.sh`・`build.sh` が通常のファイル） | なし | `tests/test_tc069_build_entry_name.py` | テスト（TC-069。PS-121・PS-124） |
| ビルドの確かめのテスト（偽の一覧・処理系の選び方・`dist/` に触らない） | なし | `tests/test_tc070_check_build.py` | テスト（TC-070。PS-124。S-12） |
| Development の一覧の範囲のテスト（名前を伏せた架空の 2 件・URL の欄と内部のホストの URL を断る） | なし | `tests/test_tc071_development_projects_scope.py` | テスト（TC-071。PS-134。G-006） |
| 集める範囲の節の点検のテスト（`docs/bonus-update.md`） | なし | `tests/test_tc072_bonus_collect_scope_doc.py` | テスト（TC-072。PS-134。G-006） |
| 作業の枝と取り込みの依頼の節の点検のテスト（`docs/bonus-update.md`。非公開の受け取りの置き場） | なし | `tests/test_tc073_private_intake_doc.py` | テスト（TC-073。PS-169。G-021） |
| 載せてはいけない値が入ったときの節の点検のテスト（`docs/bonus-update.md`） | なし | `tests/test_tc085_leaked_value_doc.py` | テスト（TC-085。PS-140。G-032） |
| 履歴の札のテスト（新機能・人の判断・知らない種類・C1〜C6） | なし | `tests/test_tc100_history_kinds.py` | テスト（TC-100。PS-196。G-101） |
| Development の整合のテスト（`done` の進捗・`project` の参照・並び） | なし | `tests/test_tc101_development_consistency.py` | テスト（TC-101。PS-196。G-101） |
| 履歴の課題と解決・C5・C6 のテスト | なし | `tests/test_tc102_history_c5_c6.py` | テスト（TC-102。PS-196。G-101） |
| 次の予定のカードと過ぎた予定の節のテスト | なし | `tests/test_tc103_next_card_and_stale_rule.py` | テスト（TC-103。PS-196。G-101） |
| Metrics の更新の記録のテスト | なし | `tests/test_tc104_metrics_update_record.py` | テスト（TC-104。PS-196。G-101） |
| `content/updates.json` の追記だけの点検 S-23（`scripts/check.sh` の ②。分かれ目の記録の列が先頭に残る） | `.ai/diagrams/sequence-m1-update-receive.md` | `tools/verify/append_only.py` | コード（PS-096。S-23。`.ai/security.md` 6.） |
| S-23 の通る形と失敗する形 | なし | `tests/test_tc060_updates_append_only.py` | テスト（TC-060・TC-062。PS-096） |
| 入口・参照・`tools/` の境界のテスト | なし | `tests/test_tc016_verify_entry.py`・`tests/test_tc017_metric_id_refs.py`・`tests/test_tc007_tools_boundary.py` | テスト（TC-016・TC-017・TC-007） |
| C1（認証情報の形）・C2（個人情報の形）の規則 | なし | `tools/verify/rules.py` | コード（PS-070。S-04・S-05。`find_credentials` は PS-033 が呼ぶ。`.ai/api.md` 3.2） |
| C3（拒否の一覧の語）と `DENY_LIST_FILE` の受け取り | なし | `tools/verify/words.py` | コード（PS-070。S-06・S-12。`.ai/api.md` 3.2） |
| C1〜C3 をかける場所（JSON の文字列・`content/text/`） | なし | `tools/verify/texts.py` | コード（PS-070。`.ai/api.md` 3.2） |
| C1〜C3 と拒否の一覧の受け渡しのテスト | なし | `tests/test_tc008_credentials.py`・`tests/test_tc009_personal.py`・`tests/test_tc010_words.py`・`tests/test_tc011_list_file.py`・`tests/test_tc055_find_credentials.py` | テスト（TC-008〜TC-011・TC-055） |
| C4 の関数 `find_home_paths` のテスト | なし | `tests/test_tc054_find_home_paths.py` | テスト（TC-054。PS-089） |
| C5・C6 の偽陽性（今の `content/`・テンプレート・CSS）のテスト | なし | `tests/test_tc056_c5_c6_false_positives.py` | テスト（TC-056。PS-090） |
| C4（内部の接続先・ホームを含む絶対パス）・C5（内部チケット）・C6（構成の細部）の規則 | なし | `tools/verify/rules_c4_c6.py` | コード（PS-071。S-07〜S-09。`find_home_paths` は PS-033 の `tools/verify/repo_scan.py` が呼ぶ。`.ai/api.md` 3.2） |
| C4〜C6 をかける場所（JSON の文字列・`content/text/`） | なし | `tools/verify/check_c4_c6.py` | コード（PS-071。`.ai/api.md` 3.2） |
| C1〜C6 の走査の土台（JSON の文字列を欄のパスつきで返す・本文のファイルを回す） | なし | `tools/verify/walk.py` | コード（PS-155。G-064。`.ai/api.md` 3.2） |
| 走査の土台の部品のテスト | なし | `tests/test_tc075_verify_walk.py` | テスト（TC-075。PS-155） |
| C4〜C6 のテスト | なし | `tests/test_tc012_internal.py`・`tests/test_tc013_tickets.py`・`tests/test_tc014_config.py` | テスト（TC-012〜TC-014） |
| C7（Metrics の定義・期間・測定区分・未計測と計測中の値）の検査 | なし | `tools/verify/check_c7.py` | コード（PS-072。S-10。`.ai/api.md` 3.2） |
| C7 のテスト | なし | `tests/test_tc015_metrics.py` | テスト（TC-015） |
| C1〜C7 のテストの一覧 | なし | `tests/verify-tests.tsv` | データ（TC-018。PS-072・PS-131） |
| テストの一覧の点検（`scripts/check.sh` ⑥） | なし | `tests/check_test_list.py` | コード（TC-018。PS-072・PS-131） |
| テストの一覧の点検のテスト | なし | `tests/test_tc018_test_list.py` | テスト（TC-018） |
| 型の検査のパッケージ | なし | `tools/verify/__init__.py` | コード（空） |
| `tools/` のパッケージ | なし | `tools/__init__.py` | コード（空） |
| テストのパッケージ | なし | `tests/__init__.py` | コード（空） |
| Overview の型 | なし | `schema/overview.schema.json` | 型（`title`・`tagline`・`concept_text`・`status`・`features`・`metric_highlights` 1 件以上。`.ai/db.md` 3.1） |
| ビルドの結果の検査 `python3 -m tools.verify --dist <dir>`（必須のファイル・拡張子・スクリプト・外への読み込み・内部の接続先・各ページの OGP） | なし | `tools/verify/dist.py` | コード（PS-073・PS-074・PS-075・PS-076・PS-077・PS-078・PS-082。PS-099。S-14。`og:image` の実在も確かめる。`admin`・`login`・`api` の名前の点検は PS-190・TC-092。全ページが同じ `style.css`・同じ「最近の更新」の帯の検査は PS-188・TC-088。4 つの表現・`<details>`・表の囲み・縦の構成図の検査は PS-189・TC-089・TC-090。`.ai/api.md` 3.2） |
| 生成したサイトの点検 S-26 の入口 `python3 -m tools.verify.dist_control <dist>`（`.html`・`.css`・`.svg` を見て、失敗は 1 行ずつ） | なし | `tools/verify/dist_control.py` | コード（TC-094。PS-193・G-077。`.ai/api.md` 3.2・`.ai/security.md` 6.） |
| レポジトリのファイルの名前の点検 S-27 の入口 `python3 -m tools.verify.personal_docs <一覧>`（職務経歴書の名前の規則 `is_resume_name` を 1 か所に持つ） | なし | `tools/verify/personal_docs.py` | コード（TC-106。PS-207・R-075。`.ai/api.md` 3.2・`.ai/security.md` 6.） |
| ビルドの結果のページの構成の検査（6 ページ・ナビゲーション・Overview と Developer の値とリンク） | なし | `tools/verify/dist_site.py`・`tests/test_tc076_portfolio_only_pages.py`・`tests/test_tc077_overview_developer_share.py` | コード・テスト（PS-176。TC-076・TC-077） |
| ビルドの結果の職務経歴書の名前と Developer の一文・https のリンクの検査 | なし | `tools/verify/dist_personal.py`・`tests/test_tc081_resume_separate.py` | コード・テスト（PS-178。TC-081） |
| 静的サイトの技術の点検（ADR 0019・外の依存とほかのビルドの入口がない） | なし | `tests/test_tc091_static_site_tech.py` | テスト（PS-190。TC-091） |
| 公開サイトの出力に管理・ログイン・フォーム・スクリプトがない点検 | なし | `tests/test_tc092_no_admin_output.py` | テスト（PS-190。TC-092） |
| CSS の見た目の規則の点検のテスト | なし | `tests/test_tc087_css_rules.py` | テスト（PS-188。TC-087） |
| 全ページの統一（`style.css`・ナビ・「最近の更新」の帯）のテスト | なし | `tests/test_tc088_site_consistency.py` | テスト（PS-188。TC-088） |
| 技術・AI・自律性の 4 つの表現（背景の画像・構成図・「いまの動き」・稼働中の点）のテスト | なし | `tests/test_tc089_expression_parts.py` | テスト（PS-189。TC-089） |
| 密度の高い画面（`<details>`・横にスクロールする囲み・縦の構成図・余白の段）のテスト | なし | `tests/test_tc090_dense_layout.py` | テスト（PS-189。TC-090） |
| 内部の欄とチケットの ID を混ぜた更新が公開前検証で失敗する点検 | なし | `tests/test_tc093_no_internal_fields.py` | テスト（PS-190。TC-093） |
| SEO・OGP と公開の境界のテスト | なし | `tests/test_tc041_ogp.py`・`tests/test_tc042_dist_internal.py`・`tests/test_tc043_dist_boundary.py` | テスト（TC-041〜TC-043。PS-082） |

## ページの生成（ビルド）

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| ビルドの入口（版の点検 → 公開前検証 → ページの生成 → ビルドの結果の検査。失敗で `dist/` を消す） | なし | `scripts/build-site.sh` | 確かめの台本（PS-073。S-12。`.ai/api.md` 3.2） |
| ビルドの確かめの入口（CI の macOS の build の段が動かす。偽の一覧で一時の木に `build-site.sh` を動かし、出力を捨てる） | なし | `scripts/build.sh` | 確かめの台本（PS-124。S-12。ADR 0019） |
| ページの生成の入口 `python3 -m tools.build content <出力先>` | なし | `tools/build/__main__.py` | コード（PS-073。`.ai/api.md` 3.2） |
| テンプレートの値の埋め込み（HTML のエスケープ） | なし | `tools/build/render.py` | コード（PS-073。S-13） |
| 本文の Markdown の変換（リンクの規則） | なし | `tools/build/markdown.py` | コード（PS-073。S-13） |
| 指標 1 件の見せ方（Overview の抜粋と metrics.html が使う） | なし | `tools/build/metrics_view.py` | コード（PS-073・PS-075） |
| Metrics（`metrics.html`）の生成と、推移の図（SVG・表） | なし | `tools/build/metrics.py`・`tools/build/metrics_chart.py` | コード（PS-075。FR-022〜FR-024。欄は `.ai/db.md` 3.1） |
| Metrics の本文のテンプレートと部品（指標のカード・推移・測定上の制約） | なし | `templates/metrics.html`・`templates/partials/metric-card.html`・`trend.html`・`limit.html` | テンプレート（PS-075） |
| Metrics の確かめ（項目と札・抜粋との一致・推移の SVG・未計測と計測中・開発コスト） | なし | `tests/test_tc026_metrics_page.py`・`tests/test_tc027_metrics_no_value.py`・`tests/test_tc028_development_cost.py` | テスト（TC-026〜TC-028。PS-075） |
| Metrics の自律・テスト・不具合・時間の指標の確かめ | なし | `tests/test_tc078_autonomy_metrics.py`・`tests/test_tc079_test_and_time_metrics.py`・`tests/test_tc080_defect_metrics.py` | テスト（TC-078〜TC-080。PS-175） |
| Architecture（`architecture.html`）の生成と、構成図（SVG）・製品名の語の点検 | なし | `tools/build/architecture.py`・`tools/build/architecture_diagram.py` | コード（PS-076。FR-025・FR-026。S-21。欄は `.ai/db.md` 3.1） |
| Architecture の本文のテンプレートと部品（役割・使用技術・境界の項目・設計判断） | なし | `templates/architecture.html`・`templates/partials/comp.html`・`chip.html`・`bound-item.html`・`decision.html` | テンプレート（PS-076） |
| Architecture の確かめ（6 項目・構成図の SVG・箱の数・C4/C6 と製品名の語） | なし | `tests/test_tc029_architecture_page.py`・`tests/test_tc030_architecture_abstraction.py` | テスト（TC-029・TC-030。PS-076） |
| Developer（`developer.html`）の生成 | なし | `tools/build/developer.py` | コード（PS-077。FR-027・FR-028。欄は `.ai/db.md` 3.1） |
| Developer の本文のテンプレートと部品（担当工程の行・開発経験とリードの 1 件） | なし | `templates/developer.html`・`templates/partials/phase-row.html`・`work.html`（役割・技術スタック・強みと関心は `comp.html`・`fact.html`・`chip.html`。連絡先のリンクは `contact-link.html`） | テンプレート（PS-077・PS-131） |
| Developer の確かめ（8 つの枠・表示名・連絡先の https のリンク・エスケープ・型の失敗）と型の欄の確かめ | なし | `tests/test_tc031_developer_page.py`・`tests/test_tc032_developer_schema.py` | テスト（TC-031・TC-032。PS-077・PS-131） |
| Developer の連絡先の型の確かめ（https のほかを断る・0 件・メールの形の `label`） | なし | `tests/test_tc068_developer_contacts.py` | テスト（TC-068。PS-131。ADR 0017） |
| 入口の想定外の例外（`<入口>: 想定外の失敗` の 1 行と終了の値 1）の確かめ | なし | `tests/test_tc084_entry_unexpected_failure.py` | テスト（TC-084。PS-157。G-058） |
| Overview（`index.html`）の生成 | なし | `tools/build/overview.py`・`templates/partials/mini-project.html` | コード（PS-073・PS-092。FR-017〜FR-019） |
| Overview の「いまの動き」とプロジェクトの進捗の panel のテスト | なし | `tests/test_tc058_overview_motion_progress.py` | テスト（TC-058。PS-092） |
| ページの生成の共通の部品（JSON の読み込み・部品のテンプレート・ページの殻） | なし | `tools/build/page.py` | コード（PS-074。Overview と Development が使う） |
| Development（`development.html`）の生成 | なし | `tools/build/development.py` | コード（PS-074。FR-020・FR-021。欄は `.ai/db.md` 3.1） |
| 生成のパッケージ | なし | `tools/build/__init__.py` | コード（空） |
| サイトの殻の値（名前・説明・`base_url`・`og_image`・ナビと導線） | なし | `templates/site.json` | 設定（PS-073・PS-082。G-029） |
| ページの殻（OGP の meta・左と本文の下の「最近の更新」・足元の最終更新日時）と Overview の本文のテンプレート | `.ai/diagrams/usecase-site.md` | `templates/layout.html`・`templates/index.html` | テンプレート（PS-073・PS-078） |
| 更新の記録の読み込みと表示（新しい順・5 件・最終更新日時・section のリンク先） | なし | `tools/build/updates_view.py` | コード（PS-078。FR-029・FR-030。欄は `.ai/db.md` 3.2） |
| 更新履歴（`updates.html`）の生成 | `.ai/diagrams/usecase-site.md` | `tools/build/updates.py` | コード（PS-078。モックは `.ai/design/mock/ac-timeline/updates.html`） |
| 更新履歴の本文のテンプレートと部品（時刻・rail の 1 件・履歴の 1 件） | なし | `templates/updates.html`・`templates/partials/time.html`・`rail-item.html`・`update-item.html` | テンプレート（PS-078） |
| 更新履歴の確かめ（並び・5 件・0 件・同じ時刻・同じ出力・エスケープ）と `verification` の確かめ（スキーマ・生成・札） | なし | `tests/test_tc033_updates_history.py`・`tests/test_tc034_updates_verification.py` | テスト（TC-033・TC-034。PS-078） |
| Development の本文のテンプレートと部品（履歴の完了・課題と解決・新機能・人の判断・次の予定・プロジェクト・0 件の文） | なし | `templates/development.html`・`templates/partials/timeline-done.html`・`timeline-issue.html`・`timeline-feature.html`・`timeline-intervention.html`・`next-item.html`・`project.html`・`empty.html` | テンプレート（PS-074・PS-196） |
| Development の確かめ（項目と時系列の順・0／1／複数件・エスケープ・型と参照の失敗）・生データの形を断るテスト | なし | `tests/test_tc024_development.py`・`tests/test_tc025_development_raw_ticket.py` | テスト（TC-024・TC-025。PS-074） |
| 部品のテンプレート（ナビ・状況・抜粋の tile・特徴・導線） | なし | `templates/partials/nav-item.html`・`fact.html`・`metric-tile.html`・`feature.html`・`section-link.html` | テンプレート（PS-073） |
| 生成物にそのまま写す CSS（モックの `style.css` から印を除いたもの） | なし | `assets/style.css` | 静的ファイル（PS-073。`.ai/design/notes.md` 9.） |
| 背景の画像（確かめたモックの画像をバイトそのままで写したもの） | なし | `assets/background.jpg` | 静的ファイル（PS-093。G-057。TC-063・TC-064） |
| Overview の確かめ・抜粋・ビルドの入口・一時の場所・拒否の一覧・エスケープのテスト | なし | `tests/test_tc020_overview.py`・`tests/test_tc021_metric_highlights.py`・`tests/test_tc022_build_script.py`・`tests/test_tc023_check_build_tmp.py`・`tests/test_tc050_build_list_file.py`・`tests/test_tc057_markdown_escape.py` | テスト（TC-020〜TC-023・TC-050・TC-057。PS-073） |
| Development の型（`projects`・`history`・`next`。`progress` は 0〜100） | なし | `schema/development.schema.json` | 型（PS-074。`.ai/db.md` 3.1） |
| Metrics の型 | なし | `schema/metrics.schema.json` | 型（`id` は `^[a-z][a-z0-9-]*$`） |
| Architecture の型 | なし | `schema/architecture.schema.json` | 型（`flow`・`components`・`technologies`・`boundary`・`safety`・`decisions`。`.ai/db.md` 3.1） |
| Developer の型 | なし | `schema/developer.schema.json` | 型（`contacts`（`{label, url}`。`url` は `^https://`）・`areas`・`bonus_role`・`phases`・`experience`（担当範囲・技術・規模・成果）・`leadership`・`stack`・`strengths`・`interests`。`.ai/db.md` 3.1） |
| 更新の記録の型 | なし | `schema/updates.schema.json` | 型（`section`・`verification: passed`） |
| Overview の公開用データ | なし | `content/overview.json` | 公開用データ（本物の中身を置ける。ADR 0019。`.ai/db.md` 3.1） |
| Development の公開用データ | なし | `content/development.json` | 公開用データ（本物の中身を置ける。ADR 0019） |
| Metrics の公開用データ | なし | `content/metrics.json` | 公開用データ（本物の中身を置ける。ADR 0019） |
| Architecture の公開用データ | なし | `content/architecture.json` | 公開用データ（本物の中身を置ける。ADR 0019） |
| Developer の公開用データ | なし | `content/developer.json` | 公開用データ（本物の中身を置ける。ADR 0019） |
| 更新の記録の公開用データ | なし | `content/updates.json` | 公開用データ（本物の中身を置ける。ADR 0019） |
| コンセプトの本文 | なし | `content/text/overview-concept.md` | 公開用の本文（本物の中身を置ける。ADR 0019） |
| 構成の流れの本文 | なし | `content/text/architecture-summary.md` | 公開用の本文（本物の中身を置ける。ADR 0019） |

## 段階の評価

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| 2026-12-11 の評価の指摘 R-001〜R-012 | なし | `.ai/reviews/0001-phase-evaluation-2026-12-11.md`（観点ごとの所見・指摘） | 秘書の段階の評価（設計（根幹）・M1） |
| 2026-12-12 の評価の指摘 R-013〜R-015 | なし | `.ai/reviews/0002-phase-evaluation-2026-12-12.md`（観点ごとの所見・指摘） | 秘書の段階の評価（設計（根幹）・M1） |
| 2026-12-13 の評価の指摘 R-016〜R-019 | なし | `.ai/reviews/0003-phase-evaluation-2026-12-13.md`（観点ごとの所見・指摘） | 秘書の段階の評価（設計（根幹）・M1） |
| 2026-12-14 の評価の指摘 R-020〜R-021 | なし | `.ai/reviews/0004-phase-evaluation-2026-12-14.md`（観点ごとの所見・指摘） | 秘書の段階の評価（設計（根幹）・M1） |
| 2026-12-14 の点検の指摘 R-022〜R-024 | なし | `.ai/reviews/0005-code-review-2026-12-14.md`（所見・指摘） | 秘書の定期の点検（コードの見直し・設計（根幹）・M1） |
| 2026-12-15 の評価の指摘 R-025〜R-028 | なし | `.ai/reviews/0006-phase-evaluation-2026-12-15.md`（観点ごとの所見・指摘） | 秘書の段階の評価（設計（詳細）・M1） |
| 2026-12-15 の評価の指摘 R-029〜R-030 | なし | `.ai/reviews/0007-phase-evaluation-2026-12-15.md`（観点ごとの所見・指摘） | 秘書の段階の評価（設計（詳細）・M1） |
| 2026-12-15 の評価の指摘 R-031 | なし | `.ai/reviews/0008-phase-evaluation-2026-12-15.md`（観点ごとの所見・指摘） | 秘書の段階の評価（設計（詳細）・M1） |
| 2026-12-15 の評価の指摘 R-032 | なし | `.ai/reviews/0009-phase-evaluation-2026-12-15.md`（観点ごとの所見・指摘） | 秘書の段階の評価（設計のレビュー・M1） |
| M1 のシーケンス図の設計のレビューの指摘 R-033〜R-038 | なし | `.ai/reviews/0010-m1-sequence-design-review.md`（読んだ範囲・確かめた結果・指摘） | 設計のレビュー（段階の手順 4・M1） |
| 2026-12-16 の評価の指摘 R-039〜R-040 | なし | `.ai/reviews/0011-phase-evaluation-2026-12-16.md`（観点ごとの所見・指摘） | 秘書の段階の評価（設計のレビュー・M1） |
| M1 の実装のセキュリティの見直しの指摘 R-041〜R-045 | なし | `.ai/reviews/0012-m1-security-review.md`（読んだ範囲・`.ai/security.md` の項目ごとの表・指摘） | セキュリティの見直し（PS-094・M1） |
| 2026-12-17 の点検の指摘 R-054〜R-058 | なし | `.ai/reviews/0014-code-review-2026-12-17.md`（所見・指摘） | 秘書の定期の点検（コードの見直し・実装・M1） |
| 2026-12-17 の評価の指摘 R-059〜R-060 | なし | `.ai/reviews/0015-phase-evaluation-2026-12-17.md`（観点ごとの所見・指摘） | 秘書の段階の評価（実装・M1） |
| 2026-12-18 の評価の指摘 R-061〜R-064 | なし | `.ai/reviews/0016-phase-evaluation-2026-12-18.md`（観点ごとの所見・指摘） | 秘書の段階の評価（実装・M1） |
| 2026-12-22 の点検の指摘 R-065 | なし | `.ai/reviews/0017-code-review-2026-12-22.md`（所見・指摘） | 秘書の定期の点検（コードの見直し・実装・M1） |
| 2026-12-22 の評価の指摘 R-066〜R-067 | なし | `.ai/reviews/0018-phase-evaluation-2026-12-22.md`（観点ごとの所見・指摘） | 秘書の段階の評価（実装・M1） |
| 2026-12-25 の点検の指摘 R-072〜R-074 | なし | `.ai/reviews/0021-code-review-2026-12-25.md`（所見・指摘） | 秘書の定期の点検（コードの見直し・実装・M2） |
| M2 の実装のセキュリティの見直しの指摘 R-075〜R-078 | なし | `.ai/reviews/0022-m2-security-review.md`（読んだ範囲・M2 の FR ごとの照らし合わせ・観点ごとの表・指摘） | セキュリティの見直し（PS-206・M2） |
| 2026-12-28 の評価の指摘 R-079〜R-086 | なし | `.ai/reviews/0023-phase-evaluation-2026-12-28.md`（観点ごとの所見・指摘） | 秘書の段階の評価（実装・M2） |
| 2026-12-28 の点検の指摘 R-087〜R-088 | なし | `.ai/reviews/0024-code-review-2026-12-28.md`（所見・指摘） | 秘書の定期の点検（コードの見直し・実装・M2） |
| 2026-12-30 の評価の指摘 R-093〜R-099 | なし | `.ai/reviews/0026-phase-evaluation-2026-12-30.md`（観点ごとの所見・指摘） | 秘書の段階の評価（実装・M2） |

## チケット

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| PS-001 | なし | `.ai/tickets/PS-001-mvp-definition.md` | MVP の定義の案を書く |
| PS-002 | なし | `.ai/tickets/PS-002-agree-mock-visual-choices.md` | R-001 モックの見た目の選択 7 つ |
| PS-003 | なし | `.ai/tickets/PS-003-decide-oq-004-by-policy.md` | R-002 OQ-004 を方針で決定にする |
| PS-004 | なし | `.ai/tickets/PS-004-deny-list-outside-repo.md` | R-003 拒否の一覧の置き場を決める |
| PS-005 | なし | `.ai/tickets/PS-005-m1-done-and-external-waits.md` | R-005 外待ちの生成が M1 の完了にかかるか決める |
| PS-006 | なし | `.ai/tickets/PS-006-take-now-decide-items-first.md` | R-013 K-001 地図をほかの K より先に作る |
| PS-007 | なし | `.ai/tickets/PS-007-one-mvp-only-change.md` | R-014 mvp.md の直しを 1 枚にまとめる |
| PS-008 | なし | `.ai/tickets/PS-008-close-done-g004-row.md` | R-015 済んだ G-004 の行を閉じる |
| PS-009 | なし | `.ai/tickets/PS-009-close-done-g007-row.md` | R-015 済んだ G-007 の行を閉じる |
| PS-010 | なし | `.ai/tickets/PS-010-brief-map.md` | K-002 ブリーフの見出しを F か「入れない」に対応させる |
| PS-011 | なし | `.ai/tickets/PS-011-architecture-adr.md` | K-004 端末と部品の構成と主な技術の ADR |
| PS-012 | なし | `.ai/tickets/PS-012-update-method-adr.md` | K-005 更新の方式の ADR |
| PS-013 | なし | `.ai/tickets/PS-013-usecase-component-diagrams.md` | K-003 ユースケース図とコンポーネント図 |
| PS-014 | なし | `.ai/tickets/PS-014-roadmap.md` | R-016 K-006 roadmap を書き M1 の順と M2 を定める |
| PS-015 | なし | `.ai/tickets/PS-015-runtime-adr.md` | R-018 処理系と版の固定を決め ADR 0002 を置き換える |
| PS-016 | なし | `.ai/tickets/PS-016-reflect-oq-007-008.md` | OQ-007・OQ-008 の答えを反映し OQ-009 を立てる |
| PS-017 | なし | `.ai/tickets/PS-017-replace-adr-0003-0004-oq-refs.md` | G-024 ADR 0003・0004 を置き換え OQ-007 の決定と OQ-009 を参照する |
| PS-018 | なし | `.ai/tickets/PS-018-reflect-oq-009.md` | OQ-009 の答えを反映する |
| PS-019 | なし | `.ai/tickets/PS-019-f03-c3-fake-example-into-g010.md` | R-022 F-03 C3 の偽の値の例を G-010 (a) の範囲に入れる |
| PS-020 | なし | `.ai/tickets/PS-020-g010-mvp-only-change.md` | G-010 mvp.md だけを直す 1 回の変更を出す（(a)） |
| PS-021 | なし | `.ai/tickets/PS-021-close-g010-row.md` | G-010 mvp.md の直しを済ませた 5 行（G-010・G-011・G-012・G-014・G-017）を閉じる（(b)） |
| PS-022 | なし | `.ai/tickets/PS-022-close-g012-row.md` | G-012 F-03 C3 を ADR 0001 にそろえた行を閉じる |
| PS-023 | なし | `.ai/tickets/PS-023-close-g014-row.md` | G-014 mvp.md を外待ちの ADR にそろえた行を閉じる |
| PS-024 | なし | `.ai/tickets/PS-024-close-g017-row.md` | G-017 F-11 にモックとの比べを足した行を閉じる |
| PS-025 | なし | `.ai/tickets/PS-025-confirm-g016-image-source.md` | G-016 背景の画像の出どころの反映を確かめる |
| PS-026 | なし | `.ai/tickets/PS-026-roadmap-m-rows-by-fr.md` | G-028 roadmap の M の行を FR-NNN で書く |
| PS-027 | なし | `.ai/tickets/PS-027-requirements.md` | PS-026 の前提 requirements.md に FR と NFR を定義する |
| PS-028 | なし | `.ai/tickets/PS-028-architecture.md` | システムアーキテクチャと技術選定を architecture.md に書く |
| PS-029 | なし | `.ai/tickets/PS-029-api-design.md` | API 設計方針を api.md に書き FR を割り当てる |
| PS-030 | なし | `.ai/tickets/PS-030-db-design.md` | DB 設計方針とデータのライフサイクルを db.md に書く |
| PS-031 | なし | `.ai/tickets/PS-031-async-design.md` | 非同期処理の設計を async.md に書く |
| PS-032 | なし | `.ai/tickets/PS-032-security-design.md` | セキュリティ設計を security.md に書く |
| PS-033 | なし | `.ai/tickets/PS-033-repo-wide-check.md` | G-038 レポジトリ全体の点検 S-16 を check.sh に足す |
| PS-034 | なし | `.ai/tickets/PS-034-features.md` | 機能一覧と優先順位を features.md に書く |
| PS-035 | なし | `.ai/tickets/PS-035-roadmap-stage-dependencies.md` | roadmap に段階どうしの依存と各段階の受け入れ条件を書く |
| PS-036 | なし | `.ai/tickets/PS-036-open-questions-structure.md` | open-questions.md を要回答・自分で決めたものの理由と ADR で整える |
| PS-037 | なし | `.ai/tickets/PS-037-isolate-list-test-from-git-config.md` | G-040 拒否の一覧の点検のテストを利用者の git の設定から切り離す |
| PS-038 | なし | `.ai/tickets/PS-038-environment-plan.md` | 開発・検証環境の構築計画を environment.md に書く（受け持ちは PS-041・PS-042） |
| PS-039 | なし | `.ai/tickets/PS-039-environment-md-master-tools.md` | R-025 environment.md の表に python3 と git の行を書く（受け持ちは PS-041・PS-042） |
| PS-040 | なし | `.ai/tickets/PS-040-merge-ledger-only-tickets.md` | R-026 帳簿だけのチケットを閉じ印を PS-021 に集める |
| PS-041 | なし | `.ai/tickets/PS-041-environment-plan-r025.md` | R-025 開発・検証環境の構築計画を environment.md に書く |
| PS-042 | なし | `.ai/tickets/PS-042-check-environment-master-tools.md` | environment.md のマスターが用意するものの表を check.sh で確かめる |
| PS-043 | なし | `.ai/tickets/PS-043-roadmap-ps042-status-g043.md` | G-043 roadmap.md 4. の PS-042 の状態をそろえる |
| PS-044 | なし | `.ai/tickets/PS-044-roadmap-missing-ticket-rows-g044.md` | G-044 roadmap.md 4. に欠けたチケットの行を足す |
| PS-045 | なし | `.ai/tickets/PS-045-roadmap-ticket-table-status-column.md` | R-029 roadmap 4. の状態の列が帳簿の直しを生み続ける |
| PS-046 | なし | `.ai/tickets/PS-046-g011-mvp-oq-refs.md` | G-011 mvp.md の OQ の参照と F-13 の費用をそろえる |
| PS-047 | なし | `.ai/tickets/PS-047-g012-mvp-f03-c3.md` | G-012 mvp.md F-03 を拒否の一覧の ADR にそろえる |
| PS-048 | なし | `.ai/tickets/PS-048-g014-mvp-external-waits-m2.md` | G-014 mvp.md の外待ちを M2 で確かめる形にする |
| PS-049 | なし | `.ai/tickets/PS-049-g017-mvp-f11-mock-compare.md` | G-017 mvp.md F-11 にモックとの比べを足す |
| PS-050 | なし | `.ai/tickets/PS-050-m1-scope-diagrams.md` | M1 の範囲の図を描き、図の「確かめた M」をそろえる |
| PS-051 | なし | `.ai/tickets/PS-051-r004-review-finding.md` | R-004 費用の上限の OQ と G-009 の出どころ（直っていることを確かめる） |
| PS-052 | なし | `.ai/tickets/PS-052-r006-review-finding.md` | R-006 著作権者の表記と表示名の問い（OQ-002 で直っていることを確かめる） |
| PS-053 | なし | `.ai/tickets/PS-053-r017-review-finding.md` | R-017 roadmap の FR の形と要求仕様の段階（PS-026 で直っていることを確かめる） |
| PS-054 | なし | `.ai/tickets/PS-054-index-map-all-files.md` | 地図に .ai/ のすべての文書と図を載せ、切れたリンクを直す |
| PS-055 | なし | `.ai/tickets/PS-055-triage-decide-now-item.md` | 仕分け 6 に「今決める」の K-NNN がないことを確かめる |
| PS-056 | なし | `.ai/tickets/PS-056-g046-ps020-ps048-adr-0006-refs.md` | G-046 PS-020・PS-048 の ADR 0003 の参照を ADR 0006 にする |
| PS-057 | なし | `.ai/tickets/PS-057-r032-m1-design-review.md` | R-032 M1 のシーケンス図を読んだ設計のレビュー |
| PS-058 | なし | `.ai/tickets/PS-058-index-map-after-ps054.md` | 地図に PS-054 のあとに足された文書を載せ、切れたリンクを直す |
| PS-059 | なし | `.ai/tickets/PS-059-r033-review-finding.md` | R-033 ビルドの結果の検査に OGP が入るかが文書でそろわない |
| PS-060 | なし | `.ai/tickets/PS-060-r034-review-finding.md` | R-034 scripts/check.sh が何を動かすかが文書でそろわない |
| PS-061 | なし | `.ai/tickets/PS-061-r035-review-finding.md` | R-035 Overview のメトリクスの抜粋の出どころが決まっていない |
| PS-062 | なし | `.ai/tickets/PS-062-index-map-after-ps058.md` | 地図に PS-058 のあとに足された文書を載せ、切れたリンクを直す |
| PS-063 | なし | `.ai/tickets/PS-063-g049-receive-diagram-requirements-source.md` | G-049 受け取りの図と requirements.md の出どころをそろえる |
| PS-064 | なし | `.ai/tickets/PS-064-roadmap-replaced-note.md` | roadmap.md の「〜で置き換え」の注記を今の状態の書き方にする |
| PS-065 | なし | `.ai/tickets/PS-065-index-map-after-ps062.md` | 地図に PS-062 のあとに足された文書を載せ、切れたリンクを直す |
| PS-066 | なし | `.ai/tickets/PS-066-index-map-verify-in-run.md` | 地図の漏れと切れをこの実行の中で照合して記録する |
| PS-067 | なし | `.ai/tickets/PS-067-m1-test-plan.md` | M1 の FR ごとのテスト項目書を書く |
| PS-068 | なし | `.ai/tickets/PS-068-m1-2-contract-python-schema-samples.md` | M1-2 公開用データの契約: 版の固定・型・サンプル |
| PS-069 | なし | `.ai/tickets/PS-069-m1-3-verify-entry-schema-check.md` | M1-3 公開前検証: 入口とスキーマの検査 |
| PS-070 | なし | `.ai/tickets/PS-070-m1-3-verify-c1-c3.md` | M1-3 公開前検証: C1〜C3 と拒否の一覧の受け渡し |
| PS-071 | なし | `.ai/tickets/PS-071-m1-3-verify-c4-c6.md` | M1-3 公開前検証: C4〜C6 |
| PS-072 | なし | `.ai/tickets/PS-072-m1-3-verify-c7-test-list.md` | M1-3 公開前検証: C7 とテストの一覧 |
| PS-073 | なし | `.ai/tickets/PS-073-m1-4-build-overview.md` | M1-4 ビルドと Overview |
| PS-074 | なし | `.ai/tickets/PS-074-m1-5-development.md` | M1-5 Development |
| PS-075 | なし | `.ai/tickets/PS-075-m1-5-metrics.md` | M1-5 Metrics |
| PS-076 | なし | `.ai/tickets/PS-076-m1-5-architecture.md` | M1-5 Architecture |
| PS-077 | なし | `.ai/tickets/PS-077-m1-5-developer.md` | M1-5 Developer |
| PS-078 | なし | `.ai/tickets/PS-078-m1-6-updates-history.md` | M1-6 更新履歴と最終更新日時 |
| PS-079 | なし | `.ai/tickets/PS-079-m1-6-outside-content-check.md` | M1-6 content/ の外の点検 |
| PS-080 | なし | `.ai/tickets/PS-080-m1-6-receive-flow-and-doc.md` | M1-6 更新の受け取りの一続きと BONUS 側の手順の文書 |
| PS-081 | なし | `.ai/tickets/PS-081-m1-7-mock-compare.md` | M1-7 モックとの比べと M1-1 の点検 |
| PS-082 | なし | `.ai/tickets/PS-082-m1-7-seo-ogp-boundary.md` | M1-7 SEO・OGP と公開の境界 |
| PS-083 | なし | `.ai/tickets/PS-083-m1-7-cost-estimate.md` | M1-7 継続運用の費用の見込み |
| PS-084 | なし | `.ai/tickets/PS-084-m1-env-check-tc.md` | 環境の計画の表の点検（S-17・S-18）に TC の番号を付ける |
| PS-085 | なし | `.ai/tickets/PS-085-m1-retros.md` | M1 開発中の失敗と再発防止を retros.md に書く |
| PS-086 | なし | `.ai/tickets/PS-086-ps068-premise-g025.md` | PS-068 の前提 G-025 を解く |
| PS-087 | なし | `.ai/tickets/PS-087-m1-retros-restore-overwrite.md` | retros.md の上書きされた節を戻し、上書きの失敗を記録する |
| PS-088 | なし | `.ai/tickets/PS-088-m1-retros-restore-overwrite.md` | retros.md の上書きされた節を戻し、上書きと戻された変更を記録する |
| PS-089 | なし | `.ai/tickets/PS-089-g052-verify-c1-c4-callable.md` | G-052 S-16 が呼ぶ C1・C4 の関数を確かめて決める |
| PS-090 | なし | `.ai/tickets/PS-090-g053-c5-c6-false-positives.md` | G-053 M1-4 のビルドで C5・C6 の偽陽性を確かめて数えない語に足す |
| PS-091 | なし | `.ai/tickets/PS-091-m1-deploy-readiness.md` | M1 の準備書 .ai/deploy/readiness.md を書く |
| PS-092 | なし | `.ai/tickets/PS-092-g056-overview-motion-progress.md` | G-056 Overview の「いまの動き」とプロジェクトの進捗の panel |
| PS-093 | なし | `.ai/tickets/PS-093-g057-background-image.md` | G-057 背景の画像を写して確かめる |
| PS-094 | なし | `.ai/tickets/PS-094-m1-security-review.md` | M1 の実装のセキュリティの見直し |
| PS-095 | なし | `.ai/tickets/PS-095-content-unknown-files.md` | R-041 `content/` の知らないファイルと記号リンクを断る |
| PS-096 | なし | `.ai/tickets/PS-096-updates-append-only.md` | R-042 `content/updates.json` が追記だけであることの点検 |
| PS-097 | なし | `.ai/tickets/PS-097-g059-compare-screenshots.md` | G-059 比べのスクリーンショット 12 枚の確かめを check.sh に入れる |
| PS-099 | なし | `.ai/tickets/PS-099-g060-og-image-exists.md` | G-060 `og:image` のファイルの実在の点検を `--dist` に足す |
| PS-100 | なし | `.ai/tickets/PS-100-m1-retros-failed-changes.md` | M1 で作られなかった変更 2 件を retros.md に記録する |
| PS-101 | なし | `.ai/tickets/PS-101-r046-recheck-compare-boundary.md` | R-046 背景の画像と content/ の守りのあとで比べと公開の境界を確かめ直す |
| PS-102 | なし | `.ai/tickets/PS-102-r047-security-tickets-first.md` | R-047 セキュリティの重大・中のチケットを M1 の残りの実装より先にする |
| PS-103 | なし | `.ai/tickets/PS-103-r048-issue-ps098-next.md` | R-048 PS-098 を次の変更として出す |
| PS-104 | なし | `.ai/tickets/PS-104-r049-background-image-path.md` | R-049 背景の画像を置く道を 1 つに決める |
| PS-105 | なし | `.ai/tickets/PS-105-r050-test-plan-waiting-table.md` | R-050 test-plan の答えを待つ表が TC と FR の数えを崩さないようにする |
| PS-106 | なし | `.ai/tickets/PS-106-r051-publish-waits-to-m2.md` | R-051 公開の作業の外待ち 4 行を M2 に向ける |
| PS-106 | なし | `.ai/tickets/PS-106-r051-publish-waits-to-m2.md` | R-051 公開の作業の外待ち 4 行を M2 に向ける |
| PS-107 | なし | `.ai/tickets/PS-107-g015-confirm-publish-waits-m2.md` | G-015 公開の作業の外待ちを M2 に向けた決定の反映を確かめる |
| PS-108 | なし | `.ai/tickets/PS-108-r054-architecture-refs-step6.md` | R-054 architecture.md 2.1 の参照の数と⑥の順を実装にそろえる |
| PS-109 | なし | `.ai/tickets/PS-109-r055-design-check-tc063.md` | R-055 ⑤ のデザインの点検の記述に TC-063 を足す |
| PS-110 | なし | `.ai/tickets/PS-110-g062-schema-failed-json-c1-c6.md` | G-062 スキーマで落ちた JSON にも C1〜C6 をかける |
| PS-111 | なし | `.ai/tickets/PS-111-g063-repo-scan-non-utf8-names.md` | G-063 repo_scan が UTF-8 でない名前を点検から外さない |
| PS-112 | なし | `.ai/tickets/PS-112-g027-confirm-adr0005-refs.md` | G-027 ADR 0005 の古い参照を ADR 0008 で直した反映を確かめる |
| PS-113 | なし | `.ai/tickets/PS-113-r059-master-work-requests.md` | R-059 M1 を閉じるマスターの作業をマスターへの依頼にする |
| PS-114 | なし | `.ai/tickets/PS-114-g066-ticket-owner-line.md` | G-066 open のチケットの 5 行目に `担当:` の行を足す |
| PS-115 | なし | `.ai/tickets/PS-115-reflect-oq-001-002-005-006.md` | OQ-001・OQ-002・OQ-005・OQ-006 の答えの反映 |
| PS-116 | なし | `.ai/tickets/PS-116-g002-developer-contacts.md` | G-002 Developer の連絡先の欄（ADR 0010） |
| PS-117 | なし | `.ai/tickets/PS-117-g005-bonus-update-review-scope.md` | G-005 `docs/bonus-update.md` の確認の範囲の文 |
| PS-118 | なし | `.ai/tickets/PS-118-r061-image-tickets-owner-job.md` | R-061 画像のチケットの担当をジョブに戻す |
| PS-119 | なし | `.ai/tickets/PS-119-r062-g067-owner-wording.md` | R-062 置く・撮るの書き方をそろえる |
| PS-120 | なし | `.ai/tickets/PS-120-r063-retros-reverts-20261217.md` | R-063 Revert 2 件を retros に足す |
| PS-121 | なし | `.ai/tickets/PS-121-ci-red-develop.md` | develop の CI を緑に戻す |
| PS-122 | なし | `.ai/tickets/PS-122-g057-background-image-request.md` | G-057 背景の画像の依頼（秘書） |
| PS-123 | なし | `.ai/tickets/PS-123-g059-screenshots-request.md` | G-059 スクリーンショット 12 枚の依頼（秘書） |
| PS-124 | なし | `.ai/tickets/PS-124-ci-build-stage.md` | CI の build の段を確かめとして動かす |
| PS-125 | なし | `.ai/tickets/PS-125-r065-check-design-exit-docstring.md` | R-065 check_design の終了の値の説明を実装に合わせる |
| PS-126 | PS-124 | `.ai/tickets/PS-126-r066-ci-build-stage-not-skipped.md` | R-066 CI を入口の名前の変更で飛ばして緑にした |
| PS-127 | なし | `.ai/tickets/PS-127-readme-upkeep.md` | README を今に合わせる（M1） |
| PS-128 | PS-124 | `.ai/tickets/PS-128-g070-ci-build-stage-result.md` | G-070 CI の macOS の build の段の結果を確かめる |
| PS-129 | なし | `.ai/tickets/PS-129-python-3-14-python-version.md` | Python の版を 3.14 に上げる |
| PS-130 | なし | `.ai/tickets/PS-130-g071-check-sh-background-comment.md` | G-071 check.sh の背景の画像のコメントを今の状態に直す |
| PS-131 | なし | `.ai/tickets/PS-131-r068-g002-developer-contacts.md` | R-068 G-002 Developer の連絡先の欄を実装する |
| PS-132 | なし | `.ai/tickets/PS-132-m1-retros-20261223.md` | M1 2026-12-23 の作られなかった変更を retros.md に記録する |
| PS-133 | PS-177 | `.ai/tickets/PS-133-g003-development-cost-publish.md` | G-003 開発コストを金額で公開する（OQ-003 の決定） |
| PS-134 | なし | `.ai/tickets/PS-134-g006-bonus-collect-scope.md` | G-006 BONUS が集める範囲（Development の一覧）を書く |
| PS-135 | なし | `.ai/tickets/PS-135-g018-mock-check.md` | G-018 モックの点検を scripts/checks/ に足す |
| PS-136 | なし | `.ai/tickets/PS-136-g020-ps001-m-line.md` | G-020 PS-001 に M の行を足す |
| PS-137 | なし | `.ai/tickets/PS-137-g021-branch-readable-before-approval.md` | G-021 承認の前の枝が読めてよいかの答えの反映 |
| PS-138 | PS-152 | `.ai/tickets/PS-138-g023-adr0001-route-refs.md` | G-023 ADR 0001 の経路の参照を決まった経路にする |
| PS-139 | なし | `.ai/tickets/PS-139-g031-bonus-send-trigger.md` | G-031 BONUS の送りのきっかけと枝の重なりを決める |
| PS-140 | PS-182 | `.ai/tickets/PS-140-g032-leaked-value-history.md` | G-032 載せてはいけない値が履歴に入ったときの手順を書く |
| PS-141 | なし | `.ai/tickets/PS-141-g033-branch-cleanup.md` | G-033 BONUS の作業の枝の後片づけを決める |
| PS-142 | なし | `.ai/tickets/PS-142-g034-updates-no-limit.md` | G-034 updates.json の件数の上限を決める |
| PS-143 | なし | `.ai/tickets/PS-143-g035-rebuild-idempotency.md` | G-035 取り込みのあとの実行の冪等性とやり直しを決める |
| PS-144 | PS-143 | `.ai/tickets/PS-144-g037-recheck-published.md` | G-037 拒否の一覧を変えたときの照合のやり直しを決める |
| PS-145 | なし | `.ai/tickets/PS-145-g039-k006-k007-done.md` | G-039 前の回の今決めるが済んだことを記録する |
| PS-146 | なし | `.ai/tickets/PS-146-g041-check-sh-self-tests.md` | G-041 図と空の文書の点検に通る形と失敗する形のテストを足す |
| PS-147 | なし | `.ai/tickets/PS-147-g042-iac-details.md` | G-042 IaC の細部を決める |
| PS-148 | なし | `.ai/tickets/PS-148-g045-oq-status-names.md` | G-045 OQ の状態の名前をそろえる |
| PS-149 | なし | `.ai/tickets/PS-149-g047-environment-tickets-done.md` | G-047 environment.md の成果物が済んだことを記録する |
| PS-150 | なし | `.ai/tickets/PS-150-g048-gaps-reason-one-line.md` | G-048 gaps の理由の写しを 1 文にする |
| PS-151 | なし | `.ai/tickets/PS-151-g050-r040-done.md` | G-050 R-040 の直しが済んだことを記録する |
| PS-152 | PS-158 | `.ai/tickets/PS-152-g051-adr0007-0013-replace.md` | G-051 ADR 0013 を置き換えて古い参照を直す |
| PS-153 | なし | `.ai/tickets/PS-153-g061-mvp-three-fixes.md` | G-061 mvp.md の参照と F-13・F-11 の文を直す |
| PS-154 | PS-147 | `.ai/tickets/PS-154-g054-deploy-monitoring-rollback.md` | G-054 デプロイのあとの監視と戻し方・リージョンを決める |
| PS-155 | なし | `.ai/tickets/PS-155-g064-verify-walk-base.md` | G-064 検証の走査の土台を 1 か所にまとめる |
| PS-156 | なし | `.ai/tickets/PS-156-g068-confirmed-label.md` | G-068 マスター確認済みの札と導入の文を決める |
| PS-157 | なし | `.ai/tickets/PS-157-g058-entry-unexpected-failure.md` | G-058 入口で想定外の例外を受ける |
| PS-158 | なし | `.ai/tickets/PS-158-g069-adr0013-refs.md` | G-069 ADR 0008・0011・0012 の参照を ADR 0013 にする |
| PS-159 | なし | `.ai/tickets/PS-159-g072-architecture-line-54.md` | G-072 architecture.md の点検の呼び出しをそろえる |
| PS-160 | なし | `.ai/tickets/PS-160-g073-adr0010-replace.md` | G-073 ADR 0010 を置き換えて受け持ちを PS-131 にする |
| PS-161 | なし | `.ai/tickets/PS-161-g074-req-portfolio-metrics-fr.md` | G-074 ポートフォリオの構成と Metrics の要件を FR と TC にする |
| PS-162 | なし | `.ai/tickets/PS-162-g075-req-resume-design-review-fr.md` | G-075 職務経歴書の分け方とデザインレビューの要件を FR と TC にする |
| PS-163 | なし | `.ai/tickets/PS-163-g076-req-design-tech-no-admin-fr.md` | G-076 デザインの表現と管理機能を持たない要件を FR と TC にする |
| PS-164 | なし | `.ai/tickets/PS-164-g077-req-no-control-process-fr.md` | G-077 操作の経路を持たない要件と進め方の要件を FR と TC にする |
| PS-165 | なし | `.ai/tickets/PS-165-g078-req-bonus-update-numbers.md` | G-078 BONUS の更新と送りの要件の番号を FR に足す |
| PS-166 | なし | `.ai/tickets/PS-166-g079-req-content-and-promises-numbers.md` | G-079 本物の中身・構成・ずっと守る約束の要件の番号を足す |
| PS-167 | なし | `.ai/tickets/PS-167-g080-retros-m1-failures-count.md` | G-080 retros の記録の節と件数をそろえる |
| PS-168 | なし | `.ai/tickets/PS-168-g081-req-dev-list-points-g008.md` | G-081 本物の一覧の受け持ちをそろえる |
| PS-169 | PS-137 | `.ai/tickets/PS-169-g021-bonus-update-private-intake.md` | G-021 `docs/bonus-update.md` を非公開の受け取りの置き場の経路に書き直す |
| PS-170 | なし | `.ai/tickets/PS-170-g090-req-pre068-send-after-close.md` | G-090 次の送りを両方の依頼が閉じたあとにそろえる |
| PS-171 | なし | `.ai/tickets/PS-171-g083-req127-mock-check-place.md` | G-083 REQ-127 の点検の場所を S-24 にそろえる |
| PS-172 | なし | `.ai/tickets/PS-172-g091-infra-declarations-check.md` | G-091 infra の置き場と秘密の値の点検を作る |
| PS-173 | なし | `.ai/tickets/PS-173-g092-mock-updates-screen-check.md` | G-092 モックの updates.html の点検を足す |
| PS-174 | なし | `.ai/tickets/PS-174-g095-verify-field-path-c4.md` | G-095 検証の欄のパスが C4 の形のとき標準エラーに出さない |
| PS-175 | なし | `.ai/tickets/PS-175-g074-metrics-autonomy-test-defect-time.md` | G-074 Metrics の自律・テスト・不具合・時間の指標を実装する |
| PS-176 | なし | `.ai/tickets/PS-176-g074-portfolio-only-pages-and-share.md` | G-074 ポートフォリオ特化のページ構成と単独で共有できる導線を確かめる |
| PS-177 | なし | `.ai/tickets/PS-177-oq003-answer-development-cost.md` | OQ-003 開発コスト（金額）を公開するかに答える |
| PS-182 | なし | `.ai/tickets/PS-182-oq010-answer-leaked-value-history.md` | OQ-010 載せてはいけない値が履歴に入ったときの扱いに答える |
| PS-178 | なし | `.ai/tickets/PS-178-g075-resume-separate-submission.md` | G-075 職務経歴書を別途出す一文と、置かない検査を足す |
| PS-179 | なし | `.ai/tickets/PS-179-g075-m2-design-review-frame.md` | G-075 M2 のデザインレビューの節と観点の表の枠を作る |
| PS-180 | PS-179, PS-181 | `.ai/tickets/PS-180-g075-m2-review-master-judgment.md` | G-075 デザインレビューの判定と、示し直した画面を確かめる |
| PS-181 | PS-179, PS-204 | `.ai/tickets/PS-181-g075-m2-review-real-content-shots.md` | G-075 本物の中身で生成したページのスクリーンショットを撮る |
| PS-183 | なし | `.ai/tickets/PS-183-r072-readme-background-shots.md` | R-072 README が背景の画像とスクショを未配置と書く |
| PS-184 | なし | `.ai/tickets/PS-184-r073-check-test-list-docstring-tc084.md` | R-073 check_test_list の説明に TC-084 の照合が抜ける |
| PS-185 | PS-174, PS-155 | `.ai/tickets/PS-185-g096-tc066-item-c4.md` | G-096 TC-066 の C4 を確かめる行の項目を C4 にする |
| PS-186 | なし | `.ai/tickets/PS-186-g097-pre089-branch-cleanup.md` | G-097 PRE-089 と枝の後片づけの決定の食い違い |
| PS-187 | PS-182 | `.ai/tickets/PS-187-g098-req197-history-rewrite.md` | G-098 REQ-197 の履歴の書き換えを OQ-010 の答えにそろえる |
| PS-188 | PS-179 | `.ai/tickets/PS-188-g076-css-rules-and-consistency.md` | G-076 見た目の規則と統一・動きの点検を足す |
| PS-189 | PS-188 | `.ai/tickets/PS-189-g076-expression-and-dense-layout.md` | G-076 技術・AI・自律性の表現と密度の高い画面の点検を足す |
| PS-190 | なし | `.ai/tickets/PS-190-g076-static-tech-no-admin-no-internal.md` | G-076 静的サイトの技術と管理機能・内部データを持たないことの点検を足す |
| PS-191 | なし | `.ai/tickets/PS-191-g099-req053-cost-spec-align.md` | G-099 開発コストの FR と TC を見直した REQ-053 にそろえる |
| PS-192 | なし | `.ai/tickets/PS-192-g101-development-history-kinds-design.md` | G-101 Development の履歴の種類と整合の FR・TC・実装のチケットを決める |
| PS-193 | PS-190 | `.ai/tickets/PS-193-g077-no-control-or-search-dist.md` | G-077 操作の経路と検索の受け口を持たない点検を足す |
| PS-194 | なし | `.ai/tickets/PS-194-g077-process-doc-checks.md` | G-077 進め方の要件の文書の点検を足す |
| PS-195 | なし | `.ai/tickets/PS-195-g102-iac-premise-by-req-numbers.md` | G-102 IaC の前提の食い違いの参照を要件の番号で書き直す |
| PS-196 | なし | `.ai/tickets/PS-196-g101-development-history-kinds-impl.md` | G-101 Development の履歴の種類と整合を実装する |
| PS-197 | なし | `.ai/tickets/PS-197-g074-execution-rate-label.md` | G-074 自律実行率の表示名を実行率の名前に直す |
| PS-198 | なし | `.ai/tickets/PS-198-g104-api-fr-layers-m2.md` | G-104 api.md の FR と受け持つ層に M2 の FR を足す |
| PS-199 | なし | `.ai/tickets/PS-199-g105-roadmap-m2-fr058.md` | G-105 roadmap の M2 の行に FR-058 を足す |
| PS-200 | なし | `.ai/tickets/PS-200-g106-adr-0009-0014-0015-check-refs.md` | G-106 ADR 0009・0014・0015 と check.sh のコメントの古い参照を直す |
| PS-201 | なし | `.ai/tickets/PS-201-g107-allocation-adr0019-refs.md` | G-107 allocation の要件の仕様の ADR 0013 の参照を ADR 0019 にする |
| PS-202 | なし | `.ai/tickets/PS-202-g108-allocation-req101-adr0020-ref.md` | G-108 allocation の REQ-101 の ADR 0001 の参照を ADR 0020 にする |
| PS-203 | なし | `.ai/tickets/PS-203-g106-adr0001-refs-to-adr0020.md` | G-106 採用の ADR と mvp.md F-03 の ADR 0001 の参照を ADR 0020 にする |
| PS-204 | PS-205, PS-210 | `.ai/tickets/PS-204-g075-real-content-for-review.md` | G-075 デザインレビューのために本物の中身を content/ に置く |
| PS-205 | なし | `.ai/tickets/PS-205-g075-tests-independent-of-sample-content.md` | G-075 架空のサンプルの中身を前提にするテストを、本物の中身でも通る確かめにする |
| PS-206 | なし | `.ai/tickets/PS-206-m2-security-review.md` | M2 のセキュリティの見直し |
| PS-207 | なし | `.ai/tickets/PS-207-r075-resume-not-in-repo-check.md` | R-075 職務経歴書のファイルをレポジトリに置かない点検を足す |
| PS-208 | なし | `.ai/tickets/PS-208-r087-readme-scripts-checks.md` | R-087 README の構成と今動くものに scripts/checks/ がない |
| PS-209 | なし | `.ai/tickets/PS-209-m2-diagrams-confirmed-m2.md` | M2 の FR にかかわる図を作り、確かめた M を M2 にする |
| PS-210 | なし | `.ai/tickets/PS-210-g001-prepare-real-developer-content.md` | G-001 Developer の本物の中身とハンドル名・連絡先を用意する |
| PS-211 | PS-214, PS-213, PS-212 | `.ai/tickets/PS-211-g008-issue-bonus-send-credential.md` | G-008 BONUS の送る用の認証情報を発行し、最初の更新を確かめる |
| PS-212 | PS-213, PS-214 | `.ai/tickets/PS-212-g009-hosting-contract-and-post-deploy-check.md` | G-009 ホスティングを契約し、デプロイのあとの接続を確かめる |
| PS-213 | PS-214 | `.ai/tickets/PS-213-g013-real-deny-list-and-secret.md` | G-013 本物の拒否の一覧を用意し、秘密の値に登録する |
| PS-214 | なし | `.ai/tickets/PS-214-g022-private-place-and-branch-protection.md` | G-022 非公開の受け取りの置き場と主の枝の保護を用意する |
| PS-215 | なし | `.ai/tickets/PS-215-g026-decide-custom-domain.md` | G-026 独自ドメインに切り替えるかを決める |
| PS-216 | なし | `.ai/tickets/PS-216-g093-choose-iac-tool.md` | G-093 宣言型の構成管理の道具と版を選ぶ |
| PS-217 | PS-211 | `.ai/tickets/PS-217-g100-confirm-development-cost-values.md` | G-100 開発コストの月ごとの金額を承認のときに確かめる |
| PS-218 | なし | `.ai/tickets/PS-218-g036-bonus-update-idempotency-doc.md` | G-036 BONUS の送りの冪等性とやり直しを docs/bonus-update.md に決めて書く |
| PS-219 | なし | `.ai/tickets/PS-219-m2-readiness-review.md` | M2 の終わりに準備書を見直す |
| PS-220 | なし | `.ai/tickets/PS-220-merge-leftovers.md` | マージのときに残った指摘を直す |
| PS-221 | なし | `.ai/tickets/PS-221-m2-retros.md` | M2 の開発中の失敗と再発防止を retros に書く |
| PS-222 | なし | `.ai/tickets/PS-222-m2-deploy-bound-master-tickets-oq.md` | M2 のデプロイにかかわるマスターのチケットをどの M で済ませるかを問う |
| PS-223 | なし | `.ai/tickets/PS-223-ps153-merge-leftovers.md` | PS-153 のマージのときに残った指摘を直す |
| PS-224 | PS-215, PS-212 | `.ai/tickets/PS-224-g026-switch-custom-domain.md` | G-026 独自ドメインに切り替える |
| PS-225 | なし | `.ai/tickets/PS-225-g114-mvp-m3-wording.md` | G-114 mvp.md の「M2 で確かめる」を M3 にする |
| PS-226 | なし | `.ai/tickets/PS-226-merge-leftovers.md` | マージのときに残った指摘を直す |
