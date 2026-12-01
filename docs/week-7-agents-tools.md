# 28 · Summary: agents and tools { #week-7-agents-tools }

## The agent loop { #loop }

```text
Task + instructions + tool descriptions
        |
        v
   [ Model ]  -- proposes an action -->  [ Your program ]
        ^                                     |
        |                                runs the tool
        |                                     |
        +------ observation (result or error) +
        |
        v
  Final answer (when the model decides it is done)
```

1. The program sends the task, instructions and tool descriptions to the model.
2. The model proposes an action, or a final answer.
3. Your program runs the action. **The model never runs code itself.**
4. The result, or the error, becomes an **observation** and goes back to the model.

You built this by hand in the [Week 1 dummy agent](dummy-agent-local.md). From Week 2 onward, a framework ran the same loop for you.

## Who does what { #parts }

| Part | Its job | In this course |
| --- | --- | --- |
| Model | Reads the context and proposes text or an action | Qwen and other models |
| Provider | Runs the model and answers API requests | Groq |
| Framework | Runs the loop, calls tools, keeps the history | smolagents, LlamaIndex, LangGraph |
| Tool | Python code that does one job and returns a result | time zone, web search, retriever, calculator |

## Tools { #tools }

A tool has a **name**, a **description**, **inputs** and an **output**. The model sees only the name, description and inputs, never your code. A tool must also be **registered** in the agent's tool list before the agent can use it.

You wrote tools in [Week 3](week-3-custom-tool.md) (`@tool` and `Tool` classes), [Week 5](week-5-tools.md) (`FunctionTool`, `QueryEngineTool`) and [Week 6](week-6-tool-agent.md) (`@tool` with `ToolNode`).

## Two ways to request an action { #action-formats }

| Format | What the model writes | Where you used it |
| --- | --- | --- |
| Code action | Python code that calls tools | `CodeAgent` in Weeks 2–4 |
| Structured tool call | A tool name and its arguments as data | `ToolCallingAgent` in Week 3, Week 5 agents, `bind_tools` in Week 6 |

Code actions can do several calls, loops and calculations in one step. Structured calls are one request at a time, so they are easier to check.

## How to tell that a tool really ran { #evidence }

| You see | Proves a tool ran? |
| --- | --- |
| A final answer that sounds right | **No.** The model can write it from memory. |
| "Thought:" text saying it will search | **No.** It is only a plan. |
| A tool call **and** its returned observation in the trace | **Yes.** |

If a tool fails, for example a blocked web search, a good agent says so instead of inventing a result. Free web search can fail for reasons outside your code, because search engines may block automated requests.

## Check your understanding { #check }

Try each question before opening the answer. You do not need to write anything down.

**1. The model proposes `get_time("Asia/Tokyo")`. Which part runs the function?**

??? success "Answer 1"

    Your program, through the framework. The model only proposes the call; the function runs on your computer and its return value becomes the observation.

**2. An agent answers "Paris has 2.1 million people", and the trace shows no tool call. Can you trust the number?**

??? success "Answer 2"

    Not from this run. It may be right, but it is **unsupported**: with no tool call and observation, the number came from the model's own text generation.

**3. You wrote a tool with a good description but did not add it to the agent's tool list. What happens?**

??? success "Answer 3"

    The agent cannot use it. The model never sees the description, and the program has no tool to run.

**4. Why is a structured tool call easier to check than a code action?**

??? success "Answer 4"

    Each structured call is one tool name with its arguments, so you can match every request with its result. A code action can hold loops and several calls, so you must read the code to know what ran.

**5. The search tool returns `SEARCH_UNAVAILABLE`. What should the final answer say?**

??? success "Answer 5"

    That the search failed and no results are available, for example: **"I could not search the web because the service was unavailable. Please try again later."** It must not list results from memory.

**Next:** [29 · RAG](week-7-rag.md).
