# 24 · Introduction to LangGraph { #week-6-introduction }

**Goal:** explain what LangGraph helps you build, describe how a workflow carries information, and sketch a route before writing Python.

You already know that an AI application can call a model and use tools. This lesson asks a different question: **when a task needs several steps, how do we decide what runs next and keep the information those steps need?**

**Your task on this page:** read the examples, draw a small workflow, and explain its steps in section 24 of `evidence.md`. You will write and run your first graph in [Lesson 25](week-6-first-graph.md). Use the [learning plan](week-6-learning-plan.md) for folder and environment preparation.

## 1. What is LangGraph? { #what-is-langgraph }

**What we do:** Learn what LangGraph is and what it is not.

**LangGraph is a software framework for building programs whose work is organized into connected steps.** A framework is a library that gives you a structure and tools for building an application. In this course, you use LangGraph from Python.

You define the individual steps, the information available to them, and the rules connecting them. LangGraph then runs those steps according to your connections and carries the information through the workflow.

A **workflow** is the sequence of actions needed to complete a task. For example, handling an email might require reading it, deciding whether it is spam, and preparing a reply. A **graph** describes those actions and their connections. Here, “graph” means a network of connected steps, not a chart of numerical results.

LangGraph is not a language model. It does not itself understand an email or write a reply. Your Python functions do the work; some of those functions can call a language model or a tool. LangGraph coordinates when those functions run.

| Question | Building block |
| --- | --- |
| What work happens here? | Node |
| What information is available? | State |
| Where can execution go next? | Edge |
| How does the whole process fit together? | Graph |

## 2. Start with a task, not an API { #why-workflow }

**What we do:** Turn an email task into steps and find where a choice is made.

Imagine an assistant called Alfred sorting fictional emails. We want these behaviors:

1. Read an email.
2. Decide whether it is spam.
3. For spam, stop without preparing a reply.
4. For a legitimate email, prepare a draft for a person to review.

The task does not have one fixed sequence for every input. It has a **decision point**: the classification determines which action happens next.

```text
                    +--> Handle spam --> End
Start --> Classify -+
                    +--> Prepare draft --> Review --> End
```

Read the arrows from left to right. After classification, this workflow takes **one** of the two routes. It does not prepare a draft and handle spam for every email. In our classroom program, review means displaying a draft for a person; no message is sent automatically.

You could implement this with ordinary Python functions and an `if` statement. LangGraph becomes useful when you want to describe and inspect several connected steps, branches, or repeated actions in one workflow. A single calculation does not need a graph framework; the purpose here is to learn how to organize a larger process.

**Pause:** point to the decision in the diagram. If the email is spam, should the review step run? Explain your answer before continuing.

??? success "Check your route"

    Classification is the decision point. Spam follows the upper route and ends. Review belongs to the lower route, so it does not run for spam.

## 3. When should I use LangGraph? { #when-to-use }

**What we do:** Learn when LangGraph helps and when plain Python is enough.

### Control or freedom?

Every AI application balances two things:

- **Freedom:** the model decides what to do next. This helps with unexpected problems, but the result is harder to predict.
- **Control:** you decide which steps are allowed and in what order. This is easier to predict and check.

Think of a trip. Freedom is telling a taxi driver, “Show me something interesting.” Control is a train line: the stops and the junctions are planned in advance. The smolagents `CodeAgent` from Week 3 is closer to the taxi. **LangGraph is closer to the train line.** You can still use a model at a stop, but you lay the tracks.

### Read an example

We want an assistant that answers a question about a document. Different documents need different handling, so the program must choose a path.

[![HF flowchart: a user question and an input document lead to a document-type check. XLS goes to a CodeAgent with pandas. PDF or TXT goes to a check for images or tables: yes goes to OCR plus LLM, no goes to LLM on text.](images/huggingface-week06/langgraph-flow.png)](images/huggingface-week06/langgraph-flow.png){ .course-figure-link }

*HF original figure, unchanged. [Source lesson](https://huggingface.co/learn/agents-course/en/unit2/langgraph/when_to_use_langgraph) · [Enlarge the figure](images/huggingface-week06/langgraph-flow.png).*

Start at the top and follow the arrows down. **Diamonds are decisions. Yellow rectangles are work.** The two rounded boxes at the top are the inputs.

1. **Two inputs arrive:** the user's question and a document.
2. **First decision:** what type of document is it?
3. **XLS (an Excel spreadsheet) goes right.** A CodeAgent writes Python code using pandas, a library for working with tables, to find the answer.
4. **PDF or TXT goes left to a second decision:** does it contain images or tables?
5. **Yes:** use OCR, then give the text to the LLM. OCR (optical character recognition) turns text in a picture into text a program can use.
6. **No:** the text is already readable, so give it straight to the LLM.

Each document follows **one** path to **one** yellow box. Try these before opening the answers:

| Document | Which final box? |
| --- | --- |
| A spreadsheet of sales (`.xls`) | ? |
| A plain text story (`.txt`) | ? |
| A PDF with a scanned receipt | ? |

??? success "Check your paths"

    The spreadsheet goes to **Use CodeAgent with pandas**. The story goes to **LLM on Text**. The scanned receipt contains an image, so it goes to **OCR + LLM**.

??? info "Where is the agent in this picture?"

    The left side uses a model but is not an agent here, because the model does not choose or call tools. The right side is an agent, because it writes and runs code. One workflow can contain both.

### Who makes the decision?

| Type of decision | Example | Same input, same path? |
| --- | --- | --- |
| A fixed rule in Python | The filename ends in `.xls` | Yes |
| A model's answer | The LLM judges whether an email is spam | Not always |

The figure uses fixed rules. A model can also make the decision, but you still define which paths exist.

### Choose the right tool

| Your task | LangGraph? |
| --- | --- |
| One calculation or one model call | Probably not; plain Python is enough |
| Several steps with decisions between them | Yes |
| Later steps need information saved by earlier steps | Yes |
| Python rules and a model work together | Yes |
| A person must approve something before it continues | Yes |
| An open-ended task where you cannot plan the steps | A freer agent may fit better |

**Could I just write `if` and `else`?** Yes, and for a small program that is fine. As a program grows, LangGraph adds help with shared state, drawing the graph, tracing what ran, and pausing for a person.

**What about LangChain?** LangChain provides common building blocks for calling models and tools. LangGraph organizes the order of the steps. They are separate packages, often used together.

**Remember:** if you can draw your task as boxes and arrows with decisions, LangGraph is a good choice.

## 4. Separate the model from the workflow { #model-and-graph }

**What we do:** See which jobs belong to Python, the model and LangGraph.

A model call and a workflow connection have different jobs.

| Part | What it does | Email example |
| --- | --- | --- |
| Python function | Performs one piece of work | Read a sample email or format a draft |
| Language model, if used | Produces a response to a prompt | Suggest whether an email is spam |
| LangGraph | Organizes the steps and their connections | Run classification, then follow the selected route |

A model's classification does not automatically send the program to another step. Your graph must include a routing rule that uses that classification.

For our first exercises, ordinary Python rules will make decisions so you can inspect the workflow without an API key. Later, a model can produce the classification while the graph still defines the allowed routes. Using a model changes how a step does its work; it does not remove the need to define the workflow.

## 5. The four building blocks { #vocabulary }

**What we do:** Learn four words: node, state, edge and graph.

We can now give names to the parts of the email workflow.

### Node: a step that does work

A **node** is a processing step, usually a Python function. It receives the current information and can return changes to that information. “Classify email” and “prepare draft” are two different nodes because they do different jobs.

### State: the information the steps share

The **state** is the data carried through the workflow. For email sorting, it could contain the email text, its classification, and a draft. The next node can read information produced by an earlier node.

State is data, not the instruction to execute a step. Saving “spam” in state records a decision; a routing rule must still use it to choose a route.

### Edge: a connection that controls what runs next

An **edge** connects steps. A direct edge always leads to the same next step. A **conditional edge** chooses a next step according to a rule, such as whether the classification is spam.

An arrow tells you where execution can go. It is not a separate copy of the email; the shared state carries the data.

### Graph: the steps and connections together

The **graph** combines the nodes, state definition, and connections into a workflow that can run. `START` and `END` mark where execution begins and ends. They are markers, not processing functions you must write.



## 6. Follow the information through one email { #state-example }

**What we do:** Follow one email and see what the program knows after each step.

Suppose the input email asks to arrange a meeting. Follow what is known at each point:

| Point in the workflow | Email | Classification | Draft |
| --- | --- | --- | --- |
| Before processing | Meeting request | Not decided yet | Not written yet |
| After classification | Same meeting request | Legitimate | Not written yet |
| After drafting | Same meeting request | Legitimate | A reply for review |

The classification step adds a decision. The drafting step uses the email and that decision to prepare a reply. The original email remains available; a node does not have to replace every item in state when it updates one item.

Now imagine the classification is **spam** instead. The conditional edge selects the spam route. The drafting node never runs, so there is no draft. This is why you must consider both **the data stored in state** and **the route through the nodes** when explaining a result.

**Try it:** add a row to your notes for the state after spam handling. Which information remains, and which item is still absent?

??? success "Suggested row"

    The email is still present, the classification is spam, and no draft has been written. Handling spam does not require running the drafting node.

## 7. A workflow can return to an earlier step { #routes }

**What we do:** See how a program can go back to a step, and how it stops.

Some tasks need a repeated action rather than a single pass. An assistant might request a calculator tool, inspect its result, and then answer.

```text
Start --> Assistant --tool requested--> Tool
              ^                         |
              +------- result ----------+
              |
              +--no tool requested--> End
```

The return arrow forms a **loop**. After a tool runs, the assistant gets another turn with its result in the message history. A stopping condition is necessary: when the assistant has no more tool requests, the workflow exits. In code, we also set a step limit so a faulty workflow cannot continue indefinitely.

You will build this in Lesson 27. For now, identify the return arrow and the exit. You do not need to know the tool-calling API yet.

## 8. Connect this to what you already know { #compare }

**What we do:** Connect this week to what you learned in Week 5.

In Week 5, LlamaIndex workflows connected steps using events: a step could produce an event that another step handled. Here you will explicitly connect nodes and define the state they share. Both approaches organize work across steps; the way you describe the connections differs.

You can understand this week's first graph without remembering LlamaIndex syntax. Focus on three questions: **what does each step do, what data does it need, and what runs next?**

## 9. Plan your first small graph { #observe }

**What we do:** Draw the small graph that you will code in Lesson 25.

Before adding email decisions or tools, build a workflow with just two actions: write a greeting, then add a sentence saying the assistant is ready. This keeps the route simple while you learn the building blocks.

```text
START --> Write greeting --> Add readiness sentence --> END
```

Draw those two action boxes in your notes and connect them in order. The input is the person's name, Bruce. The shared data starts with that name and an empty message.

| Stage | Work performed | Message afterwards |
| --- | --- | --- |
| Before either action | Keep the input name | Empty |
| Write greeting | Use the name to write a greeting | Good evening, Bruce. |
| Add readiness sentence | Append one sentence to the existing message | Good evening, Bruce. Alfred is ready. |

The second action needs the message produced by the first. That dependency explains why the order matters. The name is input data; it does not determine the execution order in this graph.

In Lesson 25, you will give these two nodes the Python names `greet` and `finish`. You will also keep a list named `visited` and add each node's name when it runs. That list is a record you create to check the order. The terminal labels `MESSAGE` and `PATH` will be printed by your own program; they are not special output automatically supplied by LangGraph.

**Predict:** if you change Bruce to Barbara, should the greeting change? Should the arrows change? Write both predictions before opening the answer.

??? success "Reason it through"

    The greeting changes because its text uses the input name. The arrows stay the same because this graph always runs the two actions in the same order. Changing input data does not by itself change the graph's connections.

## 10. Check your understanding { #check }

**What we do:** Answer five questions to check what you understood.

In section 24 of `evidence.md`, include your greeting diagram and answer:

1. What does LangGraph organize, and what work must your functions or model perform?
2. In the email workflow, which part stores the classification and which part selects the next node?
3. Why does the second greeting action need the result of the first?
4. Can a LangGraph workflow run without a language model? Give an example from this page.
5. In the tool-loop diagram, what allows the run to end?

??? success "Answer guide"

    LangGraph organizes connected processing steps and carries their state; functions and optional model calls perform the individual tasks. State stores the classification, and a conditional edge uses it to select the next node. The second greeting action appends to the message the first produced. The greeting workflow can use only Python functions, without a model. The tool loop ends when the assistant has no tool request and the exit is selected.

## Ready to build { #checkpoint }

You are ready when you can point to a step, its required data, and its next connection on your own diagram, and explain why changing a name affects the text but not the route.

**Next:** [25 · Build your first graph](week-6-first-graph.md). You will turn the greeting diagram into a Python file in small steps, then run it and inspect what each step produced.

*Further reading: [Hugging Face — Introduction to LangGraph](https://huggingface.co/learn/agents-course/en/unit2/langgraph/introduction) and [Building Blocks](https://huggingface.co/learn/agents-course/en/unit2/langgraph/building_blocks). The classroom examples and activities are local adaptations.*
