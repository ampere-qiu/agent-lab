# 第6週 · 完了確認と用語集 { #week-6-completion }

## 記録を確認する { #evidence }

**ここですること：**記録がそろっているか確認します。

`evidence.md`では次の見出しを使います。以前の見出しがあれば重複を作らず名前を変更し、記録済みの内容は残してください。

| 見出し | 残す内容 |
| --- | --- |
| 24 — Concept sketch | 処理の図とnode・state・edgeの説明 |
| 25 — My graph, output and one modification | BruceとBarbaraでの出力、経路が同じ理由 |
| 26 — Email routing | 3つのサンプルの経路、件名変更の確認、迷惑メールに返信案がない理由 |
| 27 — Tool calls and loops | 計算とメモの結果、CALL IDとRETURN IDの一致、基準のPASS、数値変更での検証失敗、ゼロ除算、戻りのエッジが必要な理由 |
| Reflection | 下の質問への回答 |

## 振り返り { #reflection }

**ここですること：**4つの質問に自分の言葉で答えます。

1. offlineのメールグラフでは、Pythonがどの判断をしますか？任意のモデルはその処理をどう変えますか？
2. offlineのツール課題で実際に実行する部分と、模擬している部分は何ですか？
3. 調べた間違いを1つ挙げ、エラーの種類、確認した行、修正内容を記録してください。
4. 要求と結果の件数が同じでも成功とは言えない例を挙げてください。

Week 6の必須部分はAPIキーなしで完了できます。任意の実モデルは成功・失敗・未実施を分けて記録します。offlineの文字起こし利用を画像認識とは呼ばないでください。キーは記録に入れません。

## 用語集 { #glossary }

**ここですること：**忘れた言葉を調べます。

| 用語 | この教材での意味 |
| --- | --- |
| Node | グラフの1つの処理を行う関数 |
| State | 処理の間で引き継ぐデータ |
| Edge | 次の処理への接続 |
| Conditional edge | ルールで選ぶ接続 |
| Route label | 分岐関数が返し、接続先と対応させるキー |
| Reducer | 既存の状態と更新を統合するルール |
| `Annotated` | 項目にreducerを付けるPythonの型の構文 |
| `add_messages` | リスト全体を置き換えずIDで履歴を統合する仕組み |
| `@tool` | Python関数にツール情報と引数形式を与えるもの |
| `bind_tools` | モデルへツールを説明するが、実行はしない処理 |
| `ToolNode` | 要求を実行してToolMessageを返すノード |
| `tools_condition` | 要求があればtoolsへ、なければ終了へ進めるルール |
| Call ID | 要求と結果を対応づける識別子 |
| Traceback | エラーの種類、ファイル、行を示す報告 |

## 最後の確認 { #checkpoint }

**ここですること：**プログラムを最後にもう一度実行します。

変更を元に戻したファイルで実行します。

```bash
python my_hello_graph.py
python my_email_graph.py
python check_my_email.py
python my_document_graph.py
python check_my_tools.py
```

期待する結果がすべて一致し、理由を記録できれば必須のoffline課題は完了です。最終回答の欠落、検証の失敗、エラー結果は、成功とせず原因を確認してください。

[Week 6の学習計画](week-6-learning-plan.md)へ戻ります。
