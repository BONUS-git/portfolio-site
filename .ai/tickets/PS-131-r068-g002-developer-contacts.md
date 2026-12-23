# PS-131 R-068 G-002 Developer の連絡先の欄を実装する
状態: open
M: M1
種類: 指摘の対応
担当: ジョブ
親: なし
依存: PS-077

## 目的

`.ai/reviews/0019-phase-evaluation-2026-12-23.md` の R-068（E-048）に対応する。

- G-002（FR-041・ADR 0010・OQ-002 の決定）を、`developer.json` の型・サンプル・`developer.html` に入れる。
- テストを TC-031・TC-032・TC-068 の文と同じ向きにする。
- G-002・FR-041・TC-031・TC-032・TC-068 の受け持ちを PS-116 から PS-131 に移す。
- C2 の規則は変えない。

## 範囲

- `schema/developer.schema.json`
  - 頂に `contacts` を必須で足す。`{label, url}` の配列で、1 件以上（`minItems: 1`）。
  - `url` には `^https://` の `pattern` を付ける。
  - すべての object を `additionalProperties: false` にする。
- `content/developer.json`
  - 架空の 1 件を足す。`url` は `https://example.invalid/contact`。
- `templates/developer.html`・`tools/build/developer.py`
  - 「連絡先」の枠に、`label` を文字にした `<a href>` を出す。値は HTML のエスケープを通す。
  - `mailto:`・`tel:` のリンクは出さない。
  - `assets/style.css` で足りなければ、`.ai/design/notes.md` 9. に書く。
- `tests/test_tc031_developer_page.py`
  - `test_tc031_display_name_is_developer_a_and_no_contact` を直す。連絡先のリンクが出て、`mailto:`・`tel:`・メールの形が出ないことを確かめる形にし、テストの名前も合わせる。
- `tests/test_tc032_developer_schema.py`
  - `FORBIDDEN` から `contact` を外す。`contacts` が頂の 1 件だけであることを確かめる。
- 新しいテスト `tests/test_tc068_developer_contacts.py`
  - 失敗するもの:
    - `url` が `mailto:`・`tel:`・`http:`・`javascript:` で始まるとき（`$.contacts[0].url`）。
    - `contacts` がないとき（`$`）と 0 件のとき（`$.contacts`）。
    - `label` に偽の `FAKE-` のメールの形を入れたとき（C2 で失敗）。
  - 失敗の出力に値を出さない。サンプルの 1 件は通る。
  - `tests/verify-tests.tsv` に TC-068 の行を足す（既存の 4 列の形）。
- 受け持ちを PS-131 に移す文書
  - `.ai/gaps.md` G-002。
  - `.ai/roadmap.md` の 4. の行と、M1-5。
  - `.ai/tests/test-plan.md` の TC-031・TC-032・TC-068。
- 受け持ちを PS-131 に移す、ほかの文書
  - `.ai/design/notes.md` 9.（302 行の「足りなければ PS-116 で決め」）。
  - `.ai/open-questions.md` の OQ-002 の本文（「G-002（連絡先の欄。PS-116）」）。番号の直しだけで、答えと暫定は変えない。
  - `.ai/tickets/PS-123-g059-screenshots-request.md`（Developer の画面を撮る前に待つ先を PS-131 にする）。
  - ADR 0010 の参照（PS-116）は、決定の中身を変えない直しなので、`.ai/gaps.md` に後回しの行を 1 つ足し（向かう M つき）、ADR 0010 を次に置き換えるときに直す。G-051 の扱いと同じ。
- `.ai/tickets/PS-116-g002-developer-contacts.md`
  - 状態の行を `状態: done` にする。
  - `## 取り下げ` の節を「PS-131 で切り直した」に直す。
- `.ai/design/compare.md`
  - Developer の行の「違い」を今の状態にする。
- 変えない: `tools/verify/rules.py`（C2）・`.ai/mvp.md`・`.ai/status.md`・`.ai/reviews/`・`LICENSE`・`README.md`・`scripts/check.sh`。

## 依存

- 前に要るもの: 頭の `依存:` の行（`.ai/roadmap.md` 4. の表のこのチケットの行）。済んでいるかは各チケットの `状態:` で見る。

## 受け入れ確認

- [ ] `schema/`・`content/`・`templates/`・`tools/build/developer.py` に `contacts` がある
- [ ] TC-031: `https://example.invalid/contact` の連絡先の枠が出て、`mailto:`・`tel:` が出ないことを確かめるテストがある。連絡先が出ないことを確かめるテストは残っていない
- [ ] TC-032: 欄名の禁止に `contact` がなく、`contacts` が頂の 1 件だけであることを確かめるテストがある
- [ ] TC-068: テストのファイルがあり、test-plan の TC-068 の文の各項目を確かめている
- [ ] テストの名前に TC の番号が入り、`tests/verify-tests.tsv` に TC-068 の行がある
- [ ] G-002・roadmap（4. と M1-5）・test-plan（TC-031・TC-032・TC-068）の受け持ちが PS-131 で、`.ai/` に PS-116 を受け持ちとして指す行がない（ADR 0010 は gaps の G-NNN の行が受け持つ）
- [ ] `.ai/design/notes.md` 9.・OQ-002 の本文・PS-123 の待つ先が PS-131 である
- [ ] PS-116 が `状態: done` で、`## 取り下げ` の節がある
- [ ] C2 の規則を変えていない
- [ ] G-002 の行の `残りはない` は、ジョブが書かない。このチケットが done になったあと、秘書が書く（AUT-87）
- [ ] `sh scripts/check.sh` が通る
