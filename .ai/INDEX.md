# 地図（INDEX）

読む順の入り口（CLAUDE.md の「読む順」）。知りたいこと → 図 → 文書の節の順に引く。`.ai/` のファイルを 1 ファイル 1 行で、
種類ごとの節に載せる。図はまだないので、図の列はどれも「なし（K-003 で作る）」。

## 足し方

- 新しいファイルを `.ai/` に足す変更で、同じ種類の節の表に 1 行足す（パスはバッククォートで囲み、.ai/ から書く）。
  バッククォートで名指すのは、レポジトリにあるパスだけにする
  - ADR（adr/NNNN-題.md）→「決めたこと（ADR）」
  - 段階の評価（reviews/NNNN-題.md）→「段階の評価」
  - チケット（tickets/PS-NNN-題.md）→「チケット」
  - 図（diagrams/種類-名前.md）→「図」。同じ変更で、その図が描く行の図の列を「なし」から図のパスに書き換える
  - デザインのモックの案やファイル（design/ の下）→「デザイン」
  - そのほかの文書（`.ai/README.md` の表にある文書）→ いちばん近い節。合う節がなければ節を足す
- 消したファイルや名前を変えたファイルは、同じ変更で行を消すか直す

## まだないもの

まだレポジトリにないので、表には載せず、パスもバッククォートで名指さない。作った変更で、その節に行を足す。

- 図 diagrams/（ユースケース図とコンポーネント図）→ K-003（PS-013）で作る。「図」に載せる

## 入り口

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| どの文書のどの節を引くか | なし（K-003 で作る） | `.ai/INDEX.md` | この地図（読む順の入り口） |
| `.ai/` にどの文書を置くか | なし（K-003 で作る） | `.ai/README.md` | `.ai/` の文書の一覧と段階の順 |

## 構想と MVP

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| マスターの構想の原文 | なし（K-003 で作る） | `.ai/brief.md` | マスターの構想の原文（変えない） |
| M1 で作るもの・入れないもの | なし（K-003 で作る） | `.ai/mvp.md`（中心の体験・M1 に入れる機能 F-01〜F-13・入れない機能） | MVP の定義 |
| ブリーフの見出しが M1 のどの F か「入れない」か | なし（K-003 で作る） | `.ai/brief-map.md`（対応の表） | ブリーフの対応（見出し 39 件 → F か入れないと理由） |

## マスターに聞くこと

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| マスターに聞くこと・決まったこと | なし（K-003 で作る） | `.ai/open-questions.md`（一覧・本文 OQ-NNN） | 未確定事項（OQ）の一覧と本文 |

## 仕分けと持ち越し

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| 今決めること・あとに回すことの仕分け | なし（K-003 で作る） | `.ai/triage.md`（最新の回が上） | 仕分けの結果（秘書の仕分けのジョブが書く） |
| 持ち越し・暫定と向かう M | なし（K-003 で作る） | `.ai/gaps.md` | 持ち越しの一覧（G-NNN） |

## 進捗

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| 実装済み・未実装・暫定対応と達成の事実 | なし（K-003 で作る） | `.ai/status.md`（達成の事実・暫定対応） | 進捗の写し（秘書がマージのたびに書く。変えない） |

## 決めたこと（ADR）

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| ADR の書き方 | なし（K-003 で作る） | `.ai/adr/README.md` | ADR の書き方と形 |
| 拒否の一覧（実在の顧客名）の置き場 | なし（K-003 で作る） | `.ai/adr/0001-deny-list-outside-repo.md`（決定・影響） | ADR 0001 拒否の一覧はレポジトリの外に置く |
| 端末と部品の構成と主な技術・モックの画面との対応 | なし（K-003 で作る） | `.ai/adr/0002-static-web-site-architecture.md`（決定の端末・部品・技術） | ADR 0002 Web の静的サイトを外の依存のない生成で作る |
| F-10 の外待ち（BONUS 側の生成・送る用の認証情報）が M1 の完了にかかるか | なし（K-003 で作る） | `.ai/adr/0003-external-waits-outside-m1-done.md`（決定・影響） | ADR 0003 F-10 の外待ちを M1 の完了にかけない |

## デザイン

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| デザインの意図・方針・合意した見た目 | なし（K-003 で作る） | `.ai/design/notes.md`（2. マスターの指示から決まる方針・6. 合意した見た目の選択・7. 制約とアクセシビリティ） | デザインのモックの意図と方針 |
| Overview の画面 | なし（K-003 で作る） | `.ai/design/mock/ac-timeline/index.html` | モック（Overview） |
| Development の画面 | なし（K-003 で作る） | `.ai/design/mock/ac-timeline/development.html` | モック（Development） |
| Metrics の画面 | なし（K-003 で作る） | `.ai/design/mock/ac-timeline/metrics.html` | モック（Metrics） |
| Architecture の画面 | なし（K-003 で作る） | `.ai/design/mock/ac-timeline/architecture.html` | モック（Architecture） |
| Developer の画面 | なし（K-003 で作る） | `.ai/design/mock/ac-timeline/developer.html` | モック（Developer） |
| 更新履歴の画面 | なし（K-003 で作る） | `.ai/design/mock/ac-timeline/updates.html` | モック（更新履歴） |
| モックの見た目の定義 | なし（K-003 で作る） | `.ai/design/mock/ac-timeline/style.css` | モックの共通のスタイルシート |
| マスターが添えた画像 | なし（K-003 で作る） | `.ai/design/mock/master-images/20261211-948c3381-01.jpg` | マスターの指示に添えられた画像（背景の参考） |

## 図

まだない（「まだないもの」の節）。図を作った変更で、ここに行を足す。

## 段階の評価

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| 2026-12-11 の評価の指摘 R-001〜R-012 | なし（K-003 で作る） | `.ai/reviews/0001-phase-evaluation-2026-12-11.md`（観点ごとの所見・指摘） | 秘書の段階の評価（設計（根幹）・M1） |
| 2026-12-12 の評価の指摘 R-013〜R-015 | なし（K-003 で作る） | `.ai/reviews/0002-phase-evaluation-2026-12-12.md`（観点ごとの所見・指摘） | 秘書の段階の評価（設計（根幹）・M1） |

## チケット

| 知りたいこと | 図 | 文書の節 | 何の文書か |
|---|---|---|---|
| PS-001 | なし（K-003 で作る） | `.ai/tickets/PS-001-mvp-definition.md` | MVP の定義の案を書く（done） |
| PS-002 | なし（K-003 で作る） | `.ai/tickets/PS-002-agree-mock-visual-choices.md` | R-001 モックの見た目の選択 7 つ（done） |
| PS-003 | なし（K-003 で作る） | `.ai/tickets/PS-003-decide-oq-004-by-policy.md` | R-002 OQ-004 を方針で決定にする（done） |
| PS-004 | なし（K-003 で作る） | `.ai/tickets/PS-004-deny-list-outside-repo.md` | R-003 拒否の一覧の置き場を決める（done） |
| PS-005 | なし（K-003 で作る） | `.ai/tickets/PS-005-m1-done-and-external-waits.md` | R-005 外待ちの生成が M1 の完了にかかるか決める（done） |
| PS-006 | なし（K-003 で作る） | `.ai/tickets/PS-006-take-now-decide-items-first.md` | R-013 K-001 地図をほかの K より先に作る（done） |
| PS-007 | なし（K-003 で作る） | `.ai/tickets/PS-007-one-mvp-only-change.md` | R-014 mvp.md の直しを 1 枚にまとめる（open） |
| PS-008 | なし（K-003 で作る） | `.ai/tickets/PS-008-close-done-g004-row.md` | R-015 済んだ G-004 の行を閉じる（open） |
| PS-009 | なし（K-003 で作る） | `.ai/tickets/PS-009-close-done-g007-row.md` | R-015 済んだ G-007 の行を閉じる（open） |
| PS-010 | なし（K-003 で作る） | `.ai/tickets/PS-010-brief-map.md` | K-002 ブリーフの見出しを F か「入れない」に対応させる（done） |
| PS-011 | なし（K-003 で作る） | `.ai/tickets/PS-011-architecture-adr.md` | K-004 端末と部品の構成と主な技術の ADR（done） |
| PS-012 | なし（K-003 で作る） | `.ai/tickets/PS-012-update-method-adr.md` | K-005 更新の方式の ADR（open） |
| PS-013 | なし（K-003 で作る） | `.ai/tickets/PS-013-usecase-component-diagrams.md` | K-003 ユースケース図とコンポーネント図（open） |
