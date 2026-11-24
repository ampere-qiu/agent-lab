# Week 06 · LangGraph { #week-6-plan }

**Goal:** understand a graph before adding an LLM: keep state, run nodes, and control which node executes next.

This week adapts [Hugging Face Agents Course Unit 2.3 — LangGraph](https://huggingface.co/learn/agents-course/en/unit2/langgraph/introduction) into runnable Python programs for your computer. You will use **Python 3.11, VS Code, and a separate `week06-exercises` folder**. The first exercises work **offline** (no API key and no Groq tokens). Lessons 26 and 27 build Alfred’s email workflow and tool loop, starting with offline checks.

## Learning route { #route }

| Order | Page | Your task |
| --- | --- | --- |
| Setup | This page | Prepare your Python folder and `evidence.md`. |
| 24 | [Introduction to LangGraph](week-6-introduction.md) | Explain what LangGraph does; sketch nodes, shared data, and routes. |
| 25 | [Build your first graph](week-6-first-graph.md) | Construct `my_hello_graph.py` in stages, run it, and change the greeting. |
| 26 | [Alfred’s email graph](week-6-email-graph.md) | Build conditional routing with legitimate and spam email samples. |
| 27 | [Alfred’s tool-using agent](week-6-tool-agent.md) | Test tools and the offline loop, then optionally connect a model. |
| Finish | [Completion and glossary](week-6-completion.md) | Check evidence and write your reflection. |

Finish the checkpoint on each page before opening the next one. Read the explanations and sketch a workflow in Lesson 24; in Lessons 25–27, create your files in the guided steps, then run and modify them.

## 1. Use the student starter { #starter }

[Download the Week 6 student starter](downloads/week06-starter.zip){ .md-button .md-button--primary }

Extract the ZIP so that `week06-exercises` sits beside your previous exercise folders inside `agent-course`. It includes **dependencies and sample data**, not completed `my_*.py` programs. In the following lessons, you will create those yourself.

| File | Purpose |
| --- | --- |
| `requirements.txt` | Python packages for the LangGraph exercises. |
| `week06_common.py` | Shared local settings and Groq connection helper for optional live runs. |
| `.env.example` | Template for a future API-key configuration; no key is needed yet. |
| `assets/emails.json` | Fictional emails for Lesson 26. |
| `assets/wayne_training_note.*` | Fictional sample note and image for Lesson 27. |

**Starter updated: 2026-11-24.** If you downloaded the ZIP before this update:

1. Do not extract the new ZIP over your folder. Extract it somewhere else.
2. Copy **`week06_common.py`** and **`assets/wayne_training_note.txt`** into your `week06-exercises` folder, replacing the old copies.
3. Keep your `my_*.py` files, `check_my_*.py` files, `evidence.md`, `.env` and `.venv`. Add any other starter file you are missing.

To check: your `week06_common.py` should contain `max_tokens=400`.

You will create the `my_*.py` programs in Lessons 25–27.

## 2. Prepare the environment { #environment }

Open **VS Code → File → Open Folder** and choose `week06-exercises`. Open a terminal. Install packages only once for this folder.

**Mac Terminal** (use the actual folder path if different):

```bash
cd ~/agent-course/week06-exercises
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
```

If `.venv` already exists and works, **do not recreate it**: just run `source .venv/bin/activate`. The completed installation should end with `No broken requirements found.`

**Windows Command Prompt:**

```bat
cd /d "%USERPROFILE%\agent-course\week06-exercises"
py -3.11 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m pip check
```

If the virtual environment already exists, activate it and skip its creation. All required offline checks in Lessons 24–27 work without editing `.env` or requesting a Groq key. Optional live Groq sections explain when a key and model are needed. A pip update notice is not an installation error.

## 3. Record real observations { #evidence }

Create `evidence.md` next to `requirements.txt` and add the headings below. If the file already exists, keep your observations and append only missing headings:

```markdown
# Week 6 — Evidence
## 24 — Concept sketch
## 25 — My graph, output and one modification
## 26 — Email routing
## 27 — Tool calls and loops
## Reflection
```

This website does not automatically save your progress. Keep your code and observations locally. Never paste the contents of your `.env` or a secret API key into evidence.

## 4. Read, run, explain { #workflow }

For each practical: **predict** what will happen, **run** the program, **inspect** the printed path, and **explain** why that path occurred. A correct-looking answer does not prove the program followed the expected route; show the actual path.

**Start:** [24 · Introduction to LangGraph](week-6-introduction.md).

*Based on [HF Unit 2.3](https://huggingface.co/learn/agents-course/en/unit2/langgraph/introduction). This local adaptation uses original fictional practice data. See the starter's `NOTICE.md`.*
