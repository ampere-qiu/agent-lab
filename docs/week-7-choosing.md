# 30 · Choosing a framework and an agent { #week-7-choosing }

This page brings Weeks 2–6 together: **which kind of agent fits a task, and which framework to build it with.** Start simple and add only what the task needs.

## 1. Do you need an agent at all? { #need-agent }

| Situation | Use |
| --- | --- |
| Fixed steps with known inputs, such as adding two numbers | **Plain Python.** No model needed. |
| Writing or summarizing text, with no outside information | **One model call.** No tools needed. |
| Different requests need different actions, or results decide the next step | **An agent.** Continue below. |

An agent costs more model calls and is harder to predict than plain code. Use one only when the model really needs to choose.

## 2. Types of agent design { #agent-types }

**Tool-calling agent:** the model asks for one tool at a time, as a tool name plus arguments.

- **Choose it when:** there are a few clear tools and you want to check every call. **A good default.**
- **Watch out for:** long tasks need many small steps.
- **You built:** `ToolCallingAgent` (Week 3), LlamaIndex agents (Week 5).

**Code agent:** the model writes Python code that calls the tools.

- **Choose it when:** one step must combine many results, loops or calculations.
- **Watch out for:** the generated code runs on your computer, and it is harder to check.
- **You built:** `CodeAgent` (Weeks 2–4).

**RAG pipeline:** every question is answered the same way: retrieve, then answer.

- **Choose it when:** every question is about your own documents.
- **Watch out for:** it can only answer from the documents.
- **You built:** the query engine (Week 5).

**Agentic RAG:** retrieval is one of the agent's tools, used only when needed.

- **Choose it when:** some questions need your documents and others need different tools.
- **Watch out for:** the agent may skip retrieval, so check the trace.
- **You built:** the Week 3 retriever agent and the Week 5 RAG agent.

**Multi-agent team:** a manager gives tasks to specialist agents, each with its own loop.

- **Choose it when:** a long task has separate roles, such as research and then writing.
- **Watch out for:** more model calls, and the team does not check its own results.
- **You built:** the Batman team (Week 4) and the agent handoff (Week 5).

**Workflow or graph:** you define the steps, branches and loops in advance.

- **Choose it when:** you know the steps, and runs must be predictable, tested or approved by a person.
- **Watch out for:** every route must be planned.
- **You built:** LlamaIndex workflows (Week 5) and LangGraph graphs (Week 6).

## 3. Freedom or control { #freedom-control }

```text
More freedom                                           More control
(model decides next step)                    (you decide the steps)
    |                                                         |
CodeAgent ---- ToolCallingAgent ---- LlamaIndex workflow ---- LangGraph
```

- Move **left** when tasks are open-ended and you cannot plan every step.
- Move **right** when mistakes are costly, steps are known, or you need to test every route.

As Week 6 put it: freedom is a taxi ("show me something interesting"); control is a train line with fixed stops.

## 4. Choosing a framework { #frameworks }

| | smolagents | LlamaIndex | LangGraph |
| --- | --- | --- | --- |
| Main idea | A small, simple agent loop | Connect your data to models | Draw the workflow as a graph |
| Best for | Quick tool-using agents and small teams | Search and questions over documents | Processes with branches, loops and approval steps |
| Weaker at | Large document collections; strict step control | Complex branching processes | Quick experiments; more code to set up |
| In this course | Weeks 2–4 | Week 5 | Week 6 |

**Rules of thumb:**

- Mostly **"call the right tool"** → smolagents.
- Mostly **"answer from my documents"** → LlamaIndex.
- Mostly **"follow these steps, with these branches"** → LangGraph.

They can be combined. For example, a LangGraph node can call a LlamaIndex query engine, or a smolagents agent can use a retriever as one of its tools.

## 5. A decision path { #decision-path }

Ask these questions in order and stop at the first answer that fits.

1. **Is it a fixed calculation or procedure that needs no model?**
    - Yes → **plain Python**.
    - No → go to question 2.
2. **Must answers come from your own documents?**
    - For every question → **a RAG pipeline** (LlamaIndex).
    - For some questions → **agentic RAG**: give the agent a retriever tool.
    - No → go to question 3.
3. **Is it a process whose steps and branches you can list in advance, such as checks and approvals?**
    - Yes → **a workflow or graph** (LangGraph).
    - No → go to question 4.
4. **Is the task long, with separate roles such as research and writing?**
    - Yes → **a multi-agent team**.
    - No → **one agent with tools**: a tool-calling agent by default, or a code agent when one step must combine many results.

## 6. Practical tips { #tips }

- **Start with the simplest design** that works, then add tools or agents only when needed.
- **Add one tool at a time** and test it directly before giving it to an agent.
- **Limit steps and searches** so a run cannot loop for a long time or use too many tokens.
- **Read the trace**, not only the final answer.
- **Plan for tool failures**, such as a search service that is unavailable, and make the agent report them honestly.

## Check your understanding { #check }

For each task, use the decision path to choose a design and a framework, then open the answer. There can be more than one good answer; compare your reasons.

**1. A student help desk must answer questions from 300 pages of university regulations and quote the rule it used.**

??? success "One good answer"

    **A RAG pipeline with vector search**, built with **LlamaIndex**. Every question is about the documents, students use their own words, and the answer must quote its source.

**2. A lab assistant answers questions about the lab's own manual, but also converts units and sometimes looks up public information online.**

??? success "One good answer"

    **Agentic RAG**: one agent with a manual-search tool, a calculator and web search, for example in **smolagents**. Only some questions need the manual, so the agent should choose.

**3. Every expense report must be checked, approved by a person if it is over a limit, and then filed. No step may be skipped.**

??? success "One good answer"

    **A graph workflow** in **LangGraph**. The steps and the branch are known in advance, a person must approve some cases, and every run must be predictable.

**4. Convert 20 temperatures from Celsius to Fahrenheit.**

??? success "One good answer"

    **No agent.** A plain Python function does this exactly, with no model calls.

**5. Compare three companies using web research, then write a one-page summary.**

??? success "One good answer"

    **A manager with a research specialist**, like the Week 4 Batman team. The specialist does the long searching in its own loop, and the manager writes the summary. Limit the number of searches.

**6. A user asks questions about a sales spreadsheet, such as "Which region grew fastest?", and each answer needs filtering, averages and comparisons.**

??? success "One good answer"

    **A code agent** (smolagents `CodeAgent`). One code step can filter the table, calculate and compare. With a tool-calling agent, the same work would need many separate calls.

**Back to:** [Week 07 summary](week-7-learning-plan.md).
