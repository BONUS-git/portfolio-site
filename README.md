# ポートフォリオサイト

## 何か

B.O.N.U.S.（Built On Newly Unlocked Salary）の活動・能力・開発実績と、開発者の経歴・技術的な実績を紹介する、就職活動にも利用できるポートフォリオサイトを構築する。

AI 秘書 B.O.N.U.S. が、マスターの構想（[.ai/brief.md](.ai/brief.md)）から企画・設計・実装を進めている。
設計と計画は [.ai/](.ai/README.md) にある。仕様書が正本で、決定は会話ではなく文書に残す。

- 形: ビルドのときにだけ HTML を作る静的なサイト。生成と検査は Python 3.14 の標準ライブラリだけで行う（[ADR 0019](.ai/adr/0019-static-site-python-3-14-check-build-ps152.md)、`.ai/environment.md` 2.）
- ページ: Overview・Architecture・Development・Metrics・Developer・更新履歴の 6 つ（`templates/site.json`）
- 入口: 設計と計画の地図は `.ai/INDEX.md`

## 今の段階

- フェーズ: 実装。今の M は M2（公開と、BONUS による更新運用の開始）。M1 は MVP の F-01〜F-13（`.ai/roadmap.md` 1.）
- 今動くもの:
  - `sh scripts/check.sh`: 版の点検、拒否の一覧の置き場の点検（本物の一覧がレポジトリにないこと）、レポジトリ全体の点検、環境の計画の表（`.ai/environment.md`）の点検、BONUS 側の手順の文書（`docs/bonus-update.md`）の点検、公開前検証、一時の場所でのページの生成とその検査、デザインの点検、`scripts/checks/` の点検（名前の順にすべて。モックの点検 S-24（`mock-safety`）、CSS の見た目の規則 TC-087（`css-rules`）、余白の段 TC-090（`spacing-scale`）、`infra/` の点検 S-25（`infra-safety`）、生成したサイトに操作の経路と検索の受け口がないことの点検 S-26（`no-control-or-search`）、職務経歴書のファイルを置かない点検 S-27（`no-personal-docs`））、テスト
  - `sh scripts/build-site.sh`: 6 ページを生成する。中身は `content/` の架空のサンプル
- まだないもの:
  - 公開（デプロイ）していないので、公開の URL はまだない。ホスティングの契約、公開、BONUS 側の収集と送りは M2（[ADR 0009](.ai/adr/0009-publish-external-waits-to-m2.md)、[.ai/deploy/readiness.md](.ai/deploy/readiness.md)）
- 細かい進捗は `.ai/status.md`、段の順は `.ai/roadmap.md` 2. を見る

## 動かし方

- 要るもの: Python 3.14 系（`.python-version`）、POSIX の `sh`、`git`。外のパッケージは要らない
- 確かめ: `sh scripts/check.sh`。ネットワークも環境変数もなしで通り、`dist/` は作らない
- ビルド: `DENY_LIST_FILE=<レポジトリの外の一覧> sh scripts/build-site.sh` で `dist/` に出力する
  - 一覧がない・空・使えないときは、公開前検証で断る
  - 手元で試すだけなら、偽の一覧 `tests/fixtures/deny-list.fake.txt` を渡せる
  - 本物の一覧はレポジトリに置かない（[ADR 0020](.ai/adr/0020-deny-list-outside-repo-ps138.md)）
- ビルドの確かめ: `sh scripts/build.sh`。偽の一覧で一時の木にビルドして捨てる（`dist/` は作らない。CI の macOS の段が動かす。[ADR 0019](.ai/adr/0019-static-site-python-3-14-check-build-ps152.md)）
- 注意:
  - `content/` に知らないファイル（`.DS_Store` も含む）があると、公開前検証が落ちる
  - `dist/` と `test-results/` はレポジトリに入れない（`.gitignore`）
- 見方: `dist/index.html` をブラウザで開く（サーバーは要らない）

## 構成

| ディレクトリ | 中身 |
|---|---|
| `content/` | 公開用データ（6 つの JSON と `content/text/*.md`。架空のサンプル） |
| `schema/` | 公開用データのスキーマ |
| `templates/` | ページのテンプレートと `site.json` |
| `assets/` | CSS と背景の画像 |
| `tools/verify/` | 公開前検証とビルドの結果の検査 |
| `tools/build/` | ページの生成 |
| `scripts/` | `check.sh`・`build-site.sh`・`build.sh`（ビルドの確かめ。CI の macOS の段が動かす）・`check-python-version.sh` |
| `scripts/checks/` | `check.sh` から動く点検の置き場（1 つ 1 ファイルの sh の台本。`check.sh` がここのファイルを名前の順にすべて、1 つずつ別のプロセスで動かし、1 つでも落ちれば失敗にする） |
| `tests/` | テスト（偽のファイルは `tests/fixtures/`） |
| `docs/` | 運用の手順（`docs/bonus-update.md`） |
| `.ai/` | 設計と計画（入口は `.ai/INDEX.md`） |
| `standards/` | 開発の標準 |

## ライセンス

Copyright (c) 2026 i.nanami. All rights reserved.（[LICENSE](LICENSE)）
コードは閲覧用に公開しているもので、利用・改変・再配布の許諾はしていない。
