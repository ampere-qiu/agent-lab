# 25 · Build your first LangGraph { #week-6-first-graph }

**Goal:** build the greeting graph yourself by creating its state, nodes, edges, and execution. Work in the `week06-exercises` folder. Create `my_hello_graph.py` by following the steps below.

## Before you start { #predict }

**What we do:** Look at the graph and guess the result before coding.

The graph we want is:

```text
START → greet → finish → END
```

The two processing nodes are Python functions. `greet` writes a greeting using the input name. `finish` appends the readiness sentence to that message. The arrows specify their execution order; `START` and `END` are the graph’s entry and exit markers.

Your program will also keep `visited`, a list of node names, to record which functions ran. After building the file, you will print both the final message and this record.

Predict: if `finish` never runs, which part of the final message would disappear? Write your prediction under section 25 of `evidence.md`.

??? success "Prediction answer"

    If finish never runs, only `Good evening, Bruce.` remains and the path is `greet`. The readiness sentence is missing.

## Step 1 — Define the shared state { #state }

**What we do:** List the data that the program will keep.

**Purpose:** `my_hello_graph.py` takes a name as input, runs two Python functions, and prints the greeting and visited-node path in the terminal. It uses no LLM.

In VS Code, select **File → New Text File**, then save it as **`my_hello_graph.py`** beside `requirements.txt`. Paste this first block:

```python title="my_hello_graph.py — start here"
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class GreetingState(TypedDict):
    name: str
    message: str
    visited: list[str]
```

??? info "Read the state definition"

    `GreetingState` describes the keys used during a run. `TypedDict` declares their intended types; it does not itself create a runtime validator. The graph stores the initial values and node updates.

    `name` is the person addressed. `message` is the text we are building. `visited` is a list of the nodes that have run; we will update it ourselves to produce a visible execution trace.

## Step 2 — Add two nodes { #nodes }

**What we do:** Write two functions. Each one does one job.

At the **bottom of the same file**, add this block. Keep everything from Step 1.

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

??? info "How the nodes update state"

    Each node receives the current state and returns only its updates. Neither function overwrites `name`. Each adds its own label to `visited`.

    A node does not have to construct the entire next state. LangGraph merges the returned updates into the existing state. In this example, each node updates `message` and `visited`. The code explicitly makes a new list instead of modifying `visited` in place.

## Step 3 — Connect the nodes { #edges }

**What we do:** Tell LangGraph which function runs first and which runs next.

Append a function that creates the graph:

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

??? info "How the connections work"

    `add_node` registers a function. `add_edge` states what runs after what. `compile()` produces the graph you can invoke. Here there is only one possible route.

**Pause and predict:** if you removed `builder.add_edge("greet", "finish")`, could the second node still run as part of this path? Explain the route before trying an edit.

??? success "If the connecting edge is removed"

    Removing only the greet → finish edge leaves greet reachable from START, but finish never runs. After invoking, the message is `Good evening, Bruce.` and the path is `greet`. Restore the edge before continuing.

## Step 4 — Invoke it and inspect the state { #run }

**What we do:** Run the graph with the name Bruce and look at the result.

Append the final block:

```python title="Append at the bottom"
def main():
    graph = build_graph()
    result = graph.invoke({"name": "Bruce", "message": "", "visited": []})
    print("MESSAGE:", result["message"])
    print("PATH:", " -> ".join(result["visited"]))


if __name__ == "__main__":
    main()
```

??? info "How execution starts"

    `invoke()` supplies the initial state and runs the compiled graph. The result holds the final message and path, which the two `print()` calls display.

Save the file. In your active virtual environment, run:

```bash
python my_hello_graph.py
```

You should now see:

```text
MESSAGE: Good evening, Bruce. Alfred is ready.
PATH: greet -> finish
```

The two `print()` calls you just added produce these labels. `MESSAGE` shows the final text in state. `PATH` joins the names in your `visited` list, recording the order of the two functions. Compare each part with the route you predicted. If the output differs, check the exact node names and edge directions. The first graph uses **no Groq credits**.

## Step 5 — Make one change { #modify }

**What we do:** Change only the name and see what changes.

In `my_hello_graph.py`, find this part in `main()`:

```python
{"name": "Bruce", "message": "", "visited": []}
```

Change only `"Bruce"` to `"Barbara"`, save, and run the program again.

What changed? What stayed the same? In `evidence.md`, record **both outputs** and explain why the path was unchanged. Then restore `"Bruce"` for the completion check.

??? success "Explanation"

    The `name` value changes the text produced by `greet`, but the edges still connect the same two nodes. The path stays `greet -> finish`. **Changing state data is not the same as changing the graph's routing.**

## Common errors { #errors }

| Symptom | Check |
| --- | --- |
| `Found edge ending at unknown node` | Node names in add_node and add_edge must match exactly. Check spelling and case. |
| `KeyError: 'visited'` | Include `"visited": []` in the initial state. TypedDict does not insert defaults or validate input for you. |
| Only greet appears | Restore the greet → finish connection. |

## Completion check { #checkpoint }

**What we do:** Check your notes before the next lesson.

Your evidence should contain the original two-line output, the modified two-line output, and short answers to these questions:

1. Which lines define the state?
2. Which functions actually change the message?
3. Which code determines the execution order?
4. Did `compile()` or `invoke()` execute the graph?

??? success "Answer guide"

    `GreetingState` describes the state. `greet` and `finish` update the message. `add_edge` specifies the route. `compile()` prepares a runnable graph; `invoke()` executes it with the supplied initial state.

**Next:** [26 · Alfred’s email graph](week-6-email-graph.md). Create `my_email_graph.py` in the guided steps on the next page.

*Adapted from [Hugging Face's LangGraph unit](https://huggingface.co/learn/agents-course/en/unit2/langgraph/building_blocks) with a local greeting example. No model is needed for this lesson.*
