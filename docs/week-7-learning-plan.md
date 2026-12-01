# Week 07 · Summary: agents, tools and RAG { #week-7-plan }

This week is a **summary of Weeks 1–6**. There is nothing to install, write or run. Read the three pages below in order. Each page ends with a short understanding check; try each question before opening its answer.

| Page | What it summarizes |
| --- | --- |
| [28 · Agents and tools](week-7-agents-tools.md) | The agent loop, who does what, and how to tell that a tool really ran |
| [29 · RAG](week-7-rag.md) | How retrieval works, keyword vs vector search, and when it goes wrong |
| [30 · Choosing a framework and an agent](week-7-choosing.md) | When and how to choose each type of agent and each framework |

## The course in one picture { #map }

| Week | Topic | Main idea |
| --- | --- | --- |
| 1 | Agent loop | The model proposes an action, the program runs it, and the result comes back as an observation |
| 2 | Tools | Time and search tools in a working template |
| 3 | smolagents | CodeAgent, structured tool calls, your own tools, RAG with BM25 |
| 4 | Teams | A manager and a specialist agent; image and browser agents |
| 5 | LlamaIndex | Documents become vectors, a query engine answers, agents use it as a tool |
| 6 | LangGraph | Nodes, shared state, routes and tool loops |

Each week added one idea, but the same loop sits underneath all of them: **a model proposes an action, your program runs it, and the result goes back to the model.**

## Key terms { #glossary }

| Term | Meaning in these lessons |
| --- | --- |
| Agent | A program where a model chooses actions, the program runs them, and results guide the next step |
| Tool | Python code with a name, description, inputs and output that an agent can call |
| Observation | The result or error returned after an action runs |
| Trace | The recorded list of actions and observations in one run |
| RAG | Retrieve relevant text, add it to the request, then generate an answer |
| Agentic RAG | RAG where the agent decides when and what to retrieve |
| BM25 | Keyword ranking based on shared, rare words |
| Embedding | A list of numbers representing the meaning of a text |
| Multi-agent system | Two or more agents, each with its own loop, that pass work between them |
| Workflow | A planned sequence of steps, possibly with branches and loops |
| State | Data carried between the steps of a workflow |

**Start:** [28 · Agents and tools](week-7-agents-tools.md).
