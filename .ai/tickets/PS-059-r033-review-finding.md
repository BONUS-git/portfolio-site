# PS-059 R-033 ビルドの結果の検査に OGP が入るかが文書でそろわない
状態: done
M: M1
種類: 指摘の対応

## 目的

`.ai/reviews/0010-m1-sequence-design-review.md` の中の指摘 R-033（区別は中）に対応する。

指摘の中身: ビルドの結果の検査（`python3 -m tools.verify --dist dist`）で何を確かめるかが文書でそろっていない。
図 `.ai/diagrams/sequence-m1-build-view.md`・`.ai/architecture.md` 3.「SEO・OGP」・`.ai/api.md` 4. の FR-036 の行は
OGP を検査で確かめるとするが、`.ai/architecture.md` 2.1 と 3. の「ビルドの結果の検査」の行には FR-036 と OGP の欄がない。
逆に、2.1 と 3. の拡張子の検査が図の分かれにない。M1-4・M1-7 で検査を作るチケットが、どれを正本にするかで作るものが
変わる。

M1 の中の文書どうしの食い違いで、マスターの判断は要らない。`.ai/open-questions.md` と `.ai/gaps.md` には行を足さない。
確かめる欄の一覧は ADR 0005 の決定（検査の対象）の中の細部なので、ADR は足さず `.ai/architecture.md` に `[assumed]` で書く。

## 範囲

- 直す: `.ai/architecture.md` 2.1 の表の「ビルドの結果の検査」の行（中の形と FR の列）、3. の表の「ビルドの結果の検査」の行
  （選ぶもの・FR・NFR の列・区別と理由の列）、3. の表の「SEO・OGP」の行（区別と理由の列の、検査で確かめること）
- 食い違う他の文書も同じ変更で直す:
  - `.ai/diagrams/sequence-m1-build-view.md` の図（ビルドの結果の検査の分かれの括弧）
  - `.ai/roadmap.md` 2.「M1-7 流れの全体の確かめ」の F-13 の行（許さない種類のファイル）
- 変える: `.ai/roadmap.md` 4. の表（PS-059 の行。4. の前書きの決まりのとおり）・`.ai/INDEX.md` の「チケット」の表（PS-059 の行。
  ほかの行は変えない）
- 読んで合うことを確かめ、変えない: `.ai/api.md` 4.（FR-036・FR-037 の行）・`.ai/async.md` 3.2・`.ai/requirements.md` の
  FR-036・FR-037・NFR-013・`.ai/security.md` S-14（守りの一覧で、OGP の欄は守りではない）・`.ai/adr/0005-*`・OQ-021
- 変えない: `.ai/mvp.md`・`.ai/design/`・`.ai/status.md`・`.ai/gaps.md`・`.ai/open-questions.md`・R-034〜R-038 の箇所・
  `scripts/check.sh` とテスト（検査を実装するのは M1-4）

## 依存

- 前に要るもの: なし（`.ai/roadmap.md` 4. の表のこのチケットの行）

## 受け入れ確認

- [x] `.ai/architecture.md` 2.1 の表の「ビルドの結果の検査」の行の中の形に、ファイルの種類と、各 HTML のタイトル・説明・
  OGP の欄を確かめることが書かれ、FR の列に FR-036 と FR-037 がある
- [x] `.ai/architecture.md` 3. の表の「ビルドの結果の検査」の行の選ぶものに「各 HTML に `<title>`・
  `<meta name="description">`・`og:title`・`og:description`・`og:image`・`og:url` があることを確かめる」が、FR・NFR の列に
  FR-036 があり、区別と理由の列に、OGP の欄が `[assumed]` で、`og:url` の値は G-029 のとおり M1 では確かめないことが
  書かれている
- [x] `.ai/diagrams/sequence-m1-build-view.md` の図の、ビルドの結果の検査で見つけた分かれの括弧が「内部への接続先・
  外への読み込み・スクリプト・許さないファイルの種類・OGP の欠け」である
- [x] `.ai/roadmap.md` 2.「M1-7 流れの全体の確かめ」の F-13 の行に「許さない種類のファイル」がある
- [x] `.ai/architecture.md` 3. の表の「SEO・OGP」の行の区別と理由の列に「各欄があることをビルドの結果の検査で確かめる
  （`og:url` の値は G-029 のとおり M1 では確かめない）」が書かれ、「値はビルドの結果の検査で確かめる」がない
- [x] `.ai/api.md` 4. の FR-036 の行（ビルドの結果の検査で確かめる）と `.ai/architecture.md` 3.「SEO・OGP」の行が、
  上の 2.1・3. の行と食い違わない
- [x] `.ai/open-questions.md` と `.ai/gaps.md` に、この変更で足した行がない
- [x] `.ai/roadmap.md` 4. の表に PS-059 の行がある
- [x] `.ai/INDEX.md` の「チケット」の表に PS-059 の行があり、ほかの行は変わっていない
- [x] 「変えない」に挙げたファイルが変わっていない
- [x] 変えたファイルに、ホームを指す絶対パスが 0 件である
- [x] `sh scripts/check.sh` が通る
