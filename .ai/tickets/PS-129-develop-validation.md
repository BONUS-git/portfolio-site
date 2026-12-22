# PS-129 develop で検証が落ちる: sh scripts/check.sh
状態: open
M: M1
種類: 指摘の対応
担当: ジョブ
親: なし
依存: なし

## 目的

develop で検証のコマンド `sh scripts/check.sh` が、変更なしでも落ちる（秘書が変更の前で走らせて確かめた。AUT-88）。これを直す。落ちたジョブ: 20261222-974178（チケット —）。

出力の末尾:

```
----------------------------------------------------------------------
Traceback (most recent call last):
  File "./tests/test_tc007_tools_boundary.py", line 129, in test_tc007_entry_opens_only_content_and_schema
    self.fail(f"想定外の場所を開いた: {full}")
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 想定外の場所を開いた: /opt/homebrew/Cellar/python@3.14/3.14.8_1/Frameworks/Python.framework/Versions/3.14/lib/python3.14/pathlib/__pycache__/__init__.cpython-314.pyc

======================================================================
FAIL: test_tc049_python_version_file_is_one_line_3_12 (tests.test_tc049_python_version.Tc049PythonVersion.test_tc049_python_version_file_is_one_line_3_12)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "./tests/test_tc049_python_version.py", line 32, in test_tc049_python_version_file_is_one_line_3_12
    self.assertEqual((ROOT / ".python-version").read_bytes(), b"3.12\n")
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: b'3.14\n' != b'3.12\n'

----------------------------------------------------------------------
Ran 409 tests in 83.651s

FAILED (failures=3)
```

## 範囲

- 落ちる理由を直す（テストか、テストが確かめるコードか、どちらが正しいかを決めて直す）
- 検証の手順を弱めて通さない（scripts/check.sh の変更・テストを消す・飛ばす）

## 受け入れ確認

- [ ] develop で `sh scripts/check.sh` が通る
- [ ] 直したことと理由を変更の説明に書く
