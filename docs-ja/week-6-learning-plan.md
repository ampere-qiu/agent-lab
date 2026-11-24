# 第06週 · LangGraph { #week-6-plan }

**目標：**LLMを追加する前に、グラフの基本を理解します。共有状態（state）を保持し、ノードを実行し、次にどのノードへ進むかを制御できるようになります。

今週は[Hugging Face Agents Course Unit 2.3 — LangGraph](https://huggingface.co/learn/agents-course/en/unit2/langgraph/introduction)を、学生のPCで動くPythonプログラムにアレンジします。**Python 3.11、VS Code、専用の`week06-exercises`フォルダ**を使用します。最初の演習は**オフライン**で動くため、APIキーもGroqのトークンも必要ありません。レッスン26と27では、オフラインでの確認から始めて、アルフレッドのメール処理とツールのループを作ります。

## 学習の順番 { #route }

| 順番 | ページ | やること |
| --- | --- | --- |
| 準備 | このページ | Python環境と`evidence.md`を用意する。 |
| 24 | [LangGraph入門](week-6-introduction.md) | LangGraphの役割を説明し、処理、共有データ、経路を図にする。 |
| 25 | [最初のグラフを作る](week-6-first-graph.md) | `my_hello_graph.py`を少しずつ組み立て、実行して挨拶文を変更する。 |
| 26 | [アルフレッドのメール処理](week-6-email-graph.md) | 正当なメールと迷惑メールの条件分岐を作る。 |
| 27 | [ツールを使うアルフレッド](week-6-tool-agent.md) | ツールとofflineのループを確認し、任意でモデルを接続する。 |
| 最後 | [完了確認と用語集](week-6-completion.md) | 記録を確認して振り返る。 |

各ページの確認を終えてから次に移ります。レッスン24では説明を読んで処理の流れを図にし、25〜27では手順に沿って自分のファイルを作成してから実行し、一部を変更します。

## 1. 学生用スターターを用意する { #starter }

[Week 6 学生用スターターをダウンロード](downloads/week06-starter.zip){ .md-button .md-button--primary }

ZIPを展開し、既存の演習フォルダと同じ`agent-course`の中に`week06-exercises`を置きます。スターターには**必要なパッケージの指定と練習用データ**が入っています。完成した`my_*.py`プログラムは入っていません。各レッスンで自分で作成します。

| ファイル | 用途 |
| --- | --- |
| `requirements.txt` | LangGraph演習で使うパッケージ。 |
| `week06_common.py` | 任意の実モデル確認で使うGroq接続・設定用ヘルパー。 |
| `.env.example` | 後で使うAPIキー設定の見本。今はキー不要。 |
| `assets/emails.json` | レッスン26で使う架空のメール。 |
| `assets/wayne_training_note.*` | レッスン27で使う架空のメモと画像。 |

**スターター更新日：2026年11月24日。**これより前の版のZIPをダウンロードした場合：

1. 新しいZIPを作業フォルダへ上書き展開せず、別の場所に展開します。
2. **`week06_common.py`**と**`assets/wayne_training_note.txt`**を`week06-exercises`へコピーし、古いファイルと置き換えます。
3. 自分の`my_*.py`、`check_my_*.py`、`evidence.md`、`.env`、`.venv`は残します。ほかに足りないスターターファイルがあれば追加します。

確認：`week06_common.py`に`max_tokens=400`があれば新しい版です。

`my_*.py`のプログラムはレッスン25〜27で作成します。

## 2. Python環境を準備する { #environment }

**VS Code → File → Open Folder**から`week06-exercises`を開き、ターミナルを表示します。パッケージのインストールは、このフォルダで一度だけ行います。

**Macのターミナル**（別の場所に保存した場合はパスを変更してください）：

```bash
cd ~/agent-course/week06-exercises
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
```

すでに`.venv`が作成され正常に使える場合は、**作り直さず**`source .venv/bin/activate`だけ実行します。`No broken requirements found.`と表示されたら、依存関係の確認が終わっています。

**Windowsのコマンドプロンプト：**

```bat
cd /d "%USERPROFILE%\agent-course\week06-exercises"
py -3.11 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m pip check
```

すでに仮想環境がある場合は、作成を省略し有効化だけ行います。レッスン24〜27の必須オフライン確認には、`.env`の編集もGroqキーも不要です。任意の実モデル確認では、キーとモデルの設定が必要です。pipの更新通知はエラーではありません。

## 3. 実際の動作を記録する { #evidence }

`requirements.txt`と同じ場所に`evidence.md`を作り、次の見出しを保存してください。すでにファイルがある場合は記録を残し、足りない見出しだけを追加してください。

```markdown
# Week 6 — Evidence
## 24 — Concept sketch
## 25 — My graph, output and one modification
## 26 — Email routing
## 27 — Tool calls and loops
## Reflection
```

見出しは英語のままで構いません。説明・考察は日本語で書けます。サイトは進捗を自動保存しないため、コードと実行結果をPCに残してください。`.env`の中身やAPIキーは記録しないでください。

## 4. 予測・実行・確認・説明 { #workflow }

毎回、まず結果を**予測**し、プログラムを**実行**し、表示された経路を**確認**して、その理由を**説明**します。回答文が正しく見えても、期待したノードを通ったとは限りません。実際の`PATH`を確認します。

**開始：**[24 · LangGraph入門](week-6-introduction.md)

*原典：[HF Unit 2.3](https://huggingface.co/learn/agents-course/en/unit2/langgraph/introduction)。練習用データは独自に作成した架空の内容です。スターターの`NOTICE.md`も参照してください。*
