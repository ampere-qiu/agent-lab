# 25 · 最初のLangGraphを作る { #week-6-first-graph }

**目標：**状態、ノード、エッジ、実行部分を少しずつ書き足して、挨拶のグラフを自分で作ります。作業場所は`week06-exercises`フォルダです。以下の手順で`my_hello_graph.py`を新規作成してください。

## 始める前に予測する { #predict }

**ここですること：**コードを書く前に、グラフを見て結果を予測します。

作るグラフは次の形です。

```text
START → greet → finish → END
```

2つの処理ノードはPython関数です。`greet`は入力の名前を使って挨拶を書き、`finish`はその文章へ準備完了の1文を追加します。矢印は実行順序を示し、`START`と`END`は開始と終了の目印です。

さらに、実行した関数名を`visited`というリストに記録します。ファイルを作成してから、最後の文章とこの記録を表示します。

**予測：**もし`finish`が実行されなければ、メッセージのどの部分がなくなりますか？予測を`evidence.md`の25の欄に書いてください。

??? success "予測の答え"

    finishが実行されなければ文章は`Good evening, Bruce.`だけで、経路は`greet`です。準備完了の文は追加されません。

## ステップ1 — 共有状態を定義する { #state }

**ここですること：**プログラムが保持するデータを決めます。

**このファイルの役割：**`my_hello_graph.py`は名前を入力として受け取り、2つのPython関数を実行し、挨拶文と通過したノードをターミナルに表示します。LLMは使いません。

VS Codeの**File → New Text File**を選び、`requirements.txt`と同じ場所に**`my_hello_graph.py`**という名前で保存します。最初に次のコードを貼り付けてください。

```python title="my_hello_graph.py — start here"
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class GreetingState(TypedDict):
    name: str
    message: str
    visited: list[str]
```

??? info "状態の定義を確認する"

    `GreetingState`は実行中に使う項目（キー）と型を表します。`TypedDict`は型の指定であり、実行時の値を自動検証する仕組みそのものではありません。グラフは最初の値を保持し、各ノードが返す更新を反映します。

    `name`は相手の名前、`message`は作成中の文章、`visited`は実行したノード名のリストです。どのノードを通ったかが目に見えるよう、今回はリストを自分で更新します。

## ステップ2 — 2つのノードを追加する { #nodes }

**ここですること：**関数を2つ書きます。それぞれ1つの仕事をします。

**同じファイルの末尾**に次を追加します。ステップ1のコードは消さないでください。

```python title="Append below GreetingState"
def greet(state: GreetingState) -> dict:
    return {
        "message": f"Good evening, {state['name']}.",
        "visited": state["visited"] + ["greet"],
    }


def finish(state: GreetingState) -> dict:
    return {
        "message": state["message"] + " Alfred is ready.",
        "visited": state["visited"] + ["finish"],
    }
```

??? info "ノードが状態を更新する仕組み"

    各ノードは現在の状態を受け取り、変更した項目を辞書で返します。どちらの関数も`name`は変更しません。`visited`には、自分が実行されたことを表す名前を1つ追加します。

    毎回すべての状態を作り直す必要はありません。LangGraphが返された辞書の内容を現在の状態に反映します。この例では`message`と`visited`だけを更新します。リストを直接書き換えず、新しいリストを作っています。

## ステップ3 — ノードをつなぐ { #edges }

**ここですること：**どの関数を先に、どの関数を次に実行するかをLangGraphに伝えます。

さらにファイルの末尾へ、グラフを組み立てる関数を追加します。

```python title="Append below finish"
def build_graph():
    builder = StateGraph(GreetingState)
    builder.add_node("greet", greet)
    builder.add_node("finish", finish)
    builder.add_edge(START, "greet")
    builder.add_edge("greet", "finish")
    builder.add_edge("finish", END)
    return builder.compile()
```

??? info "接続の仕組み"

    `add_node`は処理関数を登録し、`add_edge`は実行のつながりを指定します。`compile()`は実行できるグラフを作ります。今回は進める経路が1つだけです。

**一度止まって考えましょう：**`builder.add_edge("greet", "finish")`を取り除いたら、`finish`に進む経路は残るでしょうか？編集する前に説明してください。

??? success "接続を取り除いた場合"

    greetからfinishへのエッジだけを取り除くと、STARTからgreetへは進めますがfinishは実行されません。文章は`Good evening, Bruce.`、経路は`greet`です。続ける前に接続を戻します。

## ステップ4 — 実行して状態を確認する { #run }

**ここですること：**Bruceという名前でグラフを実行し、結果を見ます。

最後のコードをファイル末尾へ追加します。

```python title="Append at the bottom"
def main():
    graph = build_graph()
    result = graph.invoke({"name": "Bruce", "message": "", "visited": []})
    print("MESSAGE:", result["message"])
    print("PATH:", " -> ".join(result["visited"]))


if __name__ == "__main__":
    main()
```

??? info "実行が始まる仕組み"

    `invoke()`が初期状態を渡してグラフを実行します。結果には最後の文章と経路が入り、2つの`print()`が表示します。

保存してから、仮想環境を有効にしたターミナルで実行します。

```bash
python my_hello_graph.py
```

次の出力を確認してください。

```text
MESSAGE: Good evening, Bruce. Alfred is ready.
PATH: greet -> finish
```

表示のラベルは、追加した2つの`print()`が出力します。`MESSAGE`は状態にある最後の文章、`PATH`は`visited`に記録した関数名を順につないだものです。予測した経路と、表示の各部分を比べましょう。違いがあれば、ノード名やエッジの向きを確認してください。最初のグラフは**Groqのトークンを使いません**。

## ステップ5 — 1か所だけ変更する { #modify }

**ここですること：**名前だけを変え、何が変わるかを見ます。

`my_hello_graph.py`の`main()`にある次の部分を探します。

```python
{"name": "Bruce", "message": "", "visited": []}
```

`"Bruce"`だけを`"Barbara"`に変えて保存し、もう一度実行してください。

何が変わり、何が変わらなかったでしょうか？`evidence.md`に**変更前と変更後の両方の出力**を書き、経路が同じ理由を説明します。確認後は`"Bruce"`に戻してください。

??? success "解説"

    `name`の値を変えると、`greet`が作る文章は変わります。しかしエッジの接続は変わっていないので、実行経路は`greet -> finish`のままです。**状態の値を変更することと、グラフの進行経路を変更することは別です。**

## よくあるエラー { #errors }

| 症状 | 確認すること |
| --- | --- |
| `Found edge ending at unknown node` | add_nodeとadd_edgeの名前を完全に一致させます。つづりと大文字・小文字を確認します。 |
| `KeyError: 'visited'` | 初期状態に`"visited": []`を入れます。TypedDictは既定値の挿入や実行時の入力検証をしません。 |
| greetしかない | greetからfinishへの接続を戻します。 |

## 完了確認 { #checkpoint }

**ここですること：**次のレッスンの前に記録を確認します。

`evidence.md`には、最初の実行結果2行、名前を変えた後の結果2行、そして次の質問への回答を残してください。

1. 状態を定義している部分はどこですか？
2. メッセージを実際に変更する関数は何ですか？
3. 処理の順序を決めるのはどのコードですか？
4. グラフの実行を開始するのは`compile()`と`invoke()`のどちらですか？

??? success "解答のポイント"

    `GreetingState`が状態の項目を定義します。`greet`と`finish`が文章を更新し、`add_edge`が経路を指定します。`compile()`は実行可能なグラフを準備し、`invoke()`が初期状態を渡して実際に動かします。

**次へ：**[26 · アルフレッドのメール処理](week-6-email-graph.md)。次のページの手順で`my_email_graph.py`を作成します。

*出典・アレンジ：[Hugging Face LangGraph Unit](https://huggingface.co/learn/agents-course/en/unit2/langgraph/building_blocks)をもとにした挨拶の練習用プログラム。このレッスンでLLMは不要です。*
