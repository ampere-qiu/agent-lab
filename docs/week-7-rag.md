# 29 · Summary: RAG { #week-7-rag }

## What RAG is { #what-is-rag }

**RAG** (Retrieval-Augmented Generation): before the model answers, a program **retrieves** relevant text and adds it to the request. The model then **generates** an answer from that text.

Use it when answers must come from **your own documents** or from information the model may not know. RAG does not train the model; the retrieved text is part of one request only.

## The stages { #pipeline }

```text
Documents -> Split into chunks -> Index -> Store
                                              |
Question ---------------------------------> Retrieve top matches
                                              |
                                  Model writes answer from matches
                                              |
                                  Check answer against the source
```

| Stage | Week 3 (BM25) | Week 5 (LlamaIndex) |
| --- | --- | --- |
| Load | Five party notes | Ten persona files |
| Split | Text splitter | `Node` chunks |
| Index | Keyword statistics | Embeddings (vectors) |
| Store | In memory, rebuilt each run | Chroma database on disk |
| Retrieve | Keyword matching | Vector similarity |
| Generate | CodeAgent with Groq | Query engine with Groq |

## Keyword or vector search? { #bm25-vs-vectors }

| | BM25 (Week 3) | Embeddings (Week 5) |
| --- | --- | --- |
| Matches by | Shared words | Closeness in meaning |
| Finds "cheap" when the text says "low price"? | Usually not | Often yes |
| Extra model needed? | No | An embedding model |
| Easy to explain a match? | Yes | Harder |
| Choose it when | Documents are small and use the same words as the questions | People ask in their own words, or there are many documents |

## RAG or agentic RAG? { #agentic }

- **RAG:** every question follows the same steps: retrieve, then answer. Simple and predictable.
- **Agentic RAG:** retrieval is a **tool**. The agent decides whether and what to search, and can search again. Use it when some questions need retrieval and others need a different tool or none.

You built agentic RAG in [Week 3](week-3-retrieval.md) and [Week 5](week-5-agents.md#rag-agent).

## When retrieval goes wrong { #failure }

| Problem | What a good answer does |
| --- | --- |
| The fact is not in the documents | Says it is not available; does not guess |
| A similar but wrong chunk ranks first | Checks the source before using it |
| The answer adds details not in the chunk | Uses only what the source says |
| The files changed but the index did not | Rebuild the index |

**Returning text is not the same as answering.** A retriever always returns its top matches, even when none contains the answer.

## Check your understanding { #check }

Try each question before opening the answer. You do not need to write anything down.

**1. Does RAG permanently change what the model knows?**

??? success "Answer 1"

    **No.** Retrieved text is added to one request only. The model's weights do not change.

**2. A shop has 30 short product notes. Customers always type exact product codes such as "XJ-200". Which search fits better, BM25 or embeddings?**

??? success "Answer 2"

    **BM25.** The questions use exactly the same words as the notes, the collection is small, and you can see why each note matched. No embedding model is needed.

**3. The retriever returns three chunks for "What is the exam date?", but none mentions a date. What should the answer say?**

??? success "Answer 3"

    That the documents do not give an exam date. A top-ranked chunk is not proof that the answer exists, so the agent must not guess.

**4. What makes RAG "agentic"?**

??? success "Answer 4"

    The agent decides when and what to retrieve, as a tool call, and can search again after reading the results. Plain RAG always retrieves, then answers.

**5. You added new files but did not rebuild the vector index. Why can't the agent find them?**

??? success "Answer 5"

    The stored index still holds only the old chunks. It does not update by itself; rebuild it after changing the data.

**Next:** [30 · Choosing a framework and an agent](week-7-choosing.md).
