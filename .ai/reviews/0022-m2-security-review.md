# 0022 — M2 のセキュリティの見直し（2026-12-28・M2）

PS-206。M2 の FR（`.ai/roadmap.md` 1. の M2 の行の 19 件）と M2 で入った実装を、`.ai/security.md`・`.ai/environment.md`・ADR 0020（拒否の一覧）・
ADR 0014（非公開の受け取り）に照らして見直した。指摘は R-075 から続く番号で書く。コード・テスト・`scripts/`・`tools/` はこの変更では直さない。

## 読んだ範囲

- 文書: `.ai/roadmap.md` 1.・M2 の FR（`.ai/requirements.md`）・`.ai/security.md` 1.〜6.・`.ai/environment.md` 1.〜4.・ADR 0020・ADR 0014
- `tools/verify/`（`dist.py`・`dist_site.py`・`dist_control.py`・`walk.py`・`repo_scan.py`・`check_c7.py`）
- `tools/build/`（`render.py`・`developer.py`・`metrics.py`・`__main__.py`）
- そのほか: `templates/`・`assets/style.css`・`schema/developer.schema.json`・`scripts/check.sh`・`scripts/checks/`・`infra/README.md`・
  `docs/bonus-update.md`・M2 の TC（`.ai/tests/test-plan.md`）・open の M2 のチケット

## M2 の FR ごとの照らし合わせ

「照らした守り」は `.ai/security.md` の項・固定の点検（S-NNN）・ADR。「実装の箇所」は相対パス。

| FR | 要件 | 照らした守り | 実装の箇所 | TC | 結果・指摘 |
|---|---|---|---|---|---|
| FR-034 | REQ-038・087・166・190 | 1.（C1〜C7）・3.（ADR 0014 の送る用の認証情報の範囲） | `tools/verify/walk.py`・`tools/verify/check_c7.py` | TC-071・TC-072 | 問題なし。BONUS 側の収集と生成はこのレポジトリの外（G-008 `[外待ち]`） |
| FR-040 | REQ-096・106・121・156・157・166・197 | 3.（S-15）・ADR 0014・ADR 0020 | `scripts/check.sh`・`docs/bonus-update.md` | TC-073・TC-085 | 問題なし。置き場・認証情報・`CHECK_PR_BASE` の渡し方は G-008・G-022・G-030 `[外待ち]` |
| FR-042 | REQ-047 | 1.（C7・載せてはいけない値） | `tools/verify/check_c7.py`・`tools/build/metrics.py` | TC-078 | 問題なし |
| FR-043 | REQ-048 | 1.（C7） | `tools/verify/check_c7.py`・`tools/build/metrics.py` | TC-078 | 問題なし |
| FR-044 | REQ-049 | 1.（C7） | `tools/verify/check_c7.py`・`tools/build/metrics.py` | TC-078 | 問題なし |
| FR-045 | REQ-050 | 1.（C7） | `tools/verify/check_c7.py`・`tools/build/metrics.py` | TC-079 | 問題なし |
| FR-046 | REQ-051 | 1.（C5 のチケットの ID） | `tools/verify/walk.py`・`tools/verify/check_c4_c6.py` | TC-080 | 問題なし。チケットの ID は C5 で断る |
| FR-047 | REQ-052 | 1.（C7） | `tools/verify/check_c7.py`・`tools/build/metrics.py` | TC-079 | 問題なし |
| FR-048 | REQ-015 | 1.（外への読み込みなし）・S-14 | `tools/verify/dist.py`・`templates/layout.html` | TC-077 | 問題なし |
| FR-049 | REQ-004 | S-14・S-26（外のスクリプト・フォントなし） | `assets/style.css`・`tools/verify/dist.py` | TC-076 | 問題なし。書体は `system-ui`・`ui-monospace` だけ |
| FR-050 | REQ-076 | 1.（個人情報）・S-14 | `tools/verify/repo_scan.py`（S-16 は C1・C4 と受け口だけ） | TC-081（テストはまだない） | R-075 → PS-207。ビルドの結果の側と一文は PS-178 |
| FR-051 | REQ-134〜REQ-139 | 1.（実在の人や団体を載せない） | `tools/verify/dist_site.py` | TC-082 | 問題なし。画像の撮影は PS-181・PS-204 |
| FR-052 | REQ-131 | S-14・S-26 | `tools/verify/dist_site.py`・`assets/style.css` | TC-083 | 問題なし |
| FR-053 | REQ-141・147・148 | S-14（外への読み込みなし） | `assets/style.css`・`tools/verify/dist.py` | TC-087・TC-088 | 問題なし |
| FR-054 | REQ-145・146 | S-14 | `assets/style.css`・`tools/verify/dist.py` | TC-089・TC-090 | 問題なし |
| FR-055 | REQ-153 | S-14・S-26（ADR 0019 の静的サイト） | `tools/verify/dist.py`・`tools/build/__main__.py` | TC-091 | 問題なし |
| FR-056 | REQ-171・172・196 | 3.（管理機能・内部データなし） | `tools/verify/dist_control.py`・`tools/verify/dist.py` | TC-092・TC-093 | 問題なし。`admin`・`login`・`api` の名前と内部の欄を断る |
| FR-057 | REQ-173・178 | 3.（操作の経路・検索の受け口なし）・S-26 | `tools/verify/dist.py`・`tools/verify/dist_control.py` | TC-094・TC-043 | R-076 → G-109 |
| FR-058 | REQ-079〜085・087・187 | 1.（C1〜C7）・ADR 0020 | `schema/development.schema.json`・`tools/verify/walk.py`・`tools/build/render.py` | TC-100〜TC-104 | 問題なし。履歴の値は C1〜C6 にかかる |

## 観点ごとの表

| 観点 | 確かめたこと | 根拠 | 結果・指摘 |
|---|---|---|---|
| 操作の経路・検索・管理機能・内部データを公開物に持たない | フォームと検索の要素・`admin`・`login`・`api` の名前・内部の欄を断る。S-26 が生成したサイトを照らす。ビルドの結果は 8 ファイルだけ | `tools/verify/dist.py:44-45`・TC-092〜TC-094・TC-043 | 問題なし。`meta` の refresh・`frame` の要素・`ping` の属性は断らない（R-076 → G-109） |
| 秘密の値・個人を特定できる情報・実在の名前を載せない | 6 つの JSON のすべての文字列とキーに C1〜C6 をかける（Metrics・Development の履歴・`updates.json` を含む）。値はエスケープされる。連絡先は `https://` だけ。公開の文書と `infra/` に製品名はない | `tools/verify/walk.py`・`tools/build/render.py:24-33` | 問題なし。実在の人の名前は機械で見ない（`.ai/security.md` 6. の決め） |
| 職務経歴書を置かない | ビルドの結果の検査（TC-081）はまだない。レポジトリのファイルの名前を見る点検がない。名前で探した範囲ではその書類のファイルはない | `.ai/requirements.md:70`・`.ai/allocation.md:154`・`.ai/tests/test-plan.md:110`・`tools/verify/repo_scan.py:25` | R-075 → PS-207。ビルドの結果の側は PS-178 |
| Metrics・Development の履歴に載せてはいけない値が出ない | C1〜C7 を全部の文字列にかける。C7 が Metrics の値の形を見る | `tools/verify/walk.py`・`tools/verify/check_c7.py` | 問題なし |
| 外の CDN・フォント・スクリプトを使わない | レイアウトが読むのは相対の `style.css` だけ。書体は端末のもの。`url(` は `background.jpg` だけ。S-14 と S-26 がスクリプト・絶対 URL・`@import` を断る | `templates/layout.html:15`・`assets/style.css:19-20`・`assets/style.css:32` | 問題なし |

## M2 で入った固定の点検

- S-24（PS-188〜PS-190 の確かめ）・S-25（`scripts/checks/infra-safety.sh`・TC-099）・S-26（`scripts/checks/no-control-or-search.sh`・TC-094）と、
  S-14 に M2 で足した検査（PS-188〜PS-190・PS-193）を読んだ
- これらは `CHECK_SELFTEST=0` でも動く（`scripts/check.sh:182-186`）。指摘はない

## 指摘

### R-075 — レポジトリに職務経歴書を置かないことを確かめる点検がない

- 区別: 中
- 場所: `.ai/requirements.md:70`（FR-050）・`.ai/allocation.md:154`・`.ai/allocation.md:246`・`.ai/tests/test-plan.md:110`（TC-081 はビルドの結果だけを見る）・`tools/verify/repo_scan.py:25`（S-16 は C1・C4 と受け口だけ）
- 根拠: FR-050 は「レポジトリにもサイトにも置かず」と決める。今の点検はビルドの結果の側（TC-081。テストはまだない）だけで、追跡中のファイルの名前を見る点検がない
- 何が: 経歴の書類は公開レポジトリに入ると履歴に残る。M2 で本物の中身を置く（PS-204）ときの守りが、秘書の見直しだけになる
- 対応: PS-207（M2・open。`scripts/checks/` に S-27 を足し、名前の規則は PS-207 が `tools/verify/` に置く。PS-178 のビルドの結果の検査は同じ規則を呼んでよい。コードに触れるのでこの変更では切るだけ）

### R-076 — ビルドの結果の検査が `meta` の refresh・`frame` の要素・`ping` の属性を断らない

- 区別: 軽微
- 場所: `tools/verify/dist.py:41`・`tools/verify/dist.py:42`
- 根拠: 読み込む属性の一覧（`src`・`srcset`・`poster`・`data`・`action`・`formaction`）と断る要素の一覧（`script`・`iframe`・`object`・`embed`・`base`）に、`meta` の refresh・`frame`・`frameset`・`ping` がない
- 何が: 今のテンプレートにその要素はなく、公開用データの値はエスケープされるので BONUS の送りからは入らない。テンプレートを直すときの守りが足りない
- 対応: G-109（向かう M は M3）

### R-077 — `security.md` の範囲と前提が M1 のまま

- 区別: 軽微
- 場所: `.ai/security.md:3`・`.ai/security.md:13`
- 根拠: 冒頭は「範囲は M1 だけ」、前提は FR-001〜FR-041・NFR-001〜NFR-015 と書くが、6. は M2 の点検（S-24〜S-26）を持つ
- 対応: G-110（向かう M は M3）

### R-078 — 点検の番号の範囲「S-01〜S-23」が古い

- 区別: 軽微
- 場所: `.ai/environment.md:15`・`.ai/INDEX.md:77`
- 根拠: `.ai/security.md` 6. の今の範囲は S-26 まで
- 対応: G-111（向かう M は M3）

## 指摘にしなかったもの

次はすでに受け持つチケット・gaps の行がある。新しい指摘にしない。

- Developer のページの一文とビルドの結果の検査（TC-081）: PS-178
- 外待ち: G-008（送る用の認証情報）・G-013・G-022（本物の拒否の一覧）・G-030（`CHECK_PR_BASE` を渡す設定）・G-009
- 本番の URL: G-029。`infra/` の宣言のファイル: G-093
- 実在の人の名前は機械で見ない（`.ai/security.md` 6. の決め）
- 中身を置く PS-204 と、テストを中身によらない形にする PS-205

## 持ち越し

- 中: R-075 → PS-207（M2・open。コードに触れる実装はこの変更でしない）
- 軽微: R-076 → G-109・R-077 → G-110・R-078 → G-111（どれも向かう M は M3）
