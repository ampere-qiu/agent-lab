# Week 6 · Completion and glossary { #week-6-completion }

## Check your evidence { #evidence }

**What we do:** Check that your notes are complete.

Use these exact headings in `evidence.md`. Rename an older heading rather than making a duplicate. Keep any work already written under it.

| Heading | What to include |
| --- | --- |
| 24 — Concept sketch | Your workflow diagram and an explanation of node, state and edge |
| 25 — My graph, output and one modification | Bruce and Barbara outputs, and why the route stays the same |
| 26 — Email routing | All three sample paths, the changed-subject check and why spam has no draft |
| 27 — Tool calls and loops | Math and note results; matching CALL ID and RETURN ID; baseline PASS; changed-arithmetic assertion failure; zero-division error; why an answer needs the return edge |
| Reflection | Your answers to the questions below |

## Reflection { #reflection }

**What we do:** Answer four questions in your own words.

1. Which decision is made by Python in the offline email graph? How would the optional model change that step?
2. What does the offline tool demo really execute, and what does it simulate?
3. Which mistake did you investigate? Record the error type, the line you checked and the change that fixed it.
4. Give an example where matching call counts would still not prove success.

You can complete Week 6 without an API key. Record optional live attempts separately as successful, failed or not attempted; never label an offline transcript run as image recognition. Keep credentials out of evidence.

## Quick glossary { #glossary }

**What we do:** Look up any word you forgot.

| Term | Meaning in these lessons |
| --- | --- |
| Node | A function that performs one graph step |
| State | Data the graph carries between steps |
| Edge | Connection to the next step |
| Conditional edge | Connection chosen by a routing rule |
| Route label | Key returned by a router and matched to a destination |
| Reducer | Rule for combining an update with existing state |
| `Annotated` | Python typing syntax attaching the reducer to a field |
| `add_messages` | Merge history by message ID rather than replacing the list |
| `@tool` | Give a Python function tool metadata and an argument schema |
| `bind_tools` | Describe tools to a model; it does not run those tools |
| `ToolNode` | Execute tool requests and return `ToolMessage` results |
| `tools_condition` | Route assistant tool requests to `tools`; otherwise end |
| Call ID | Identifier connecting a request to its result |
| Traceback | Error report showing the exception type, file and line |

## Final check { #checkpoint }

**What we do:** Run your programs one last time.

Run your restored original versions:

```bash
python my_hello_graph.py
python my_email_graph.py
python check_my_email.py
python my_document_graph.py
python check_my_tools.py
```

If all expected results match and your evidence explains them, the required offline work is complete. A missing final answer, a failed assertion or an error result is something to investigate, not a successful check.

Return to the [Week 6 learning plan](week-6-learning-plan.md).
