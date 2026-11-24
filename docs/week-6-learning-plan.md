# Week 06 · LangGraph { #week-6-plan }

**Goal:** understand a graph before adding an LLM: keep state, run nodes, and control which node executes next.

This week adapts [Hugging Face Agents Course Unit 2.3 — LangGraph](https://huggingface.co/learn/agents-course/en/unit2/langgraph/introduction) into runnable Python programs for your computer. You will use **Python 3.11, VS Code, and a separate `week06-exercises` folder**. The first exercises work **offline** (no API key and no Groq tokens). Lessons 26 and 27 build Alfred’s email workflow and tool loop, starting with offline checks.

## Learning route { #route }

**What we do:** See the pages for this week and the order to follow.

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

**What we do:** Download the files you need and put them in the right folder.

[Download the Week 6 student starter](downloads/week06-starter.zip){ .md-button .md-button--primary }

Extract the ZIP so that `week06-exercises` sits beside your previous exercise folders inside `agent-course`. It includes **dependencies and sample data**, not completed `my_*.py` programs. In the following lessons, you will create those yourself.

| File | Purpose |
| --- | --- |
| `requirements.txt` | Python packages for the LangGraph exercises. |
| `week06_common.py` | Shared local settings and Groq connection helper for optional live runs. |
| `.env.example` | Template for your `.env` file. You need `.env` only for the Groq programs. |
| `assets/emails.json` | Fictional emails for Lesson 26. |
| `assets/wayne_training_note.*` | Fictional sample note and image for Lesson 27. |

**First time downloading Week 6?** Extract the ZIP and continue to **2. Prepare the environment**. You have nothing to replace.

??? info "Only if you downloaded Week 6 on or before 2026-11-24: update two files"

    Two starter files changed. Your own work stays the same.

    1. Download the ZIP again. Extract it in **Downloads**, not over your existing folder. This is the **new folder**.
    2. Copy these two files from the **new folder** to the same place in your **existing folder** (`agent-course/week06-exercises`). When the computer asks, choose **Replace**.

    | Copy from the new folder | To your existing folder |
    | --- | --- |
    | `week06_common.py` | `week06_common.py` |
    | `assets/wayne_training_note.txt` | `assets/wayne_training_note.txt` |

    Copy only these two files. Do not replace the whole `assets` folder or your own work: `my_*.py`, `check_my_*.py`, `evidence.md`, `.env` and `.venv`.

    **Check:** open `week06_common.py` in your existing folder. If you see `max_tokens=400`, it is the new version.

You will create the `my_*.py` programs in Lessons 25–27.

## 2. Prepare the environment { #environment }

**What we do:** Make a separate Python space for Week 6 and install the packages.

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

### Do not forget: create `.env` with your Groq key { #env }

**What we do:** Save your Groq key in a private file, so the Groq programs can use it.

You need this before the **Groq programs** (`my_email_groq.py` and `my_document_groq.py`). The offline programs do not need it.

If you already have `.env`, keep it and only check the key. Otherwise, copy the template in the `week06-exercises` terminal.

**Mac Terminal:**

```bash
cp -n .env.example .env
```

**Windows Command Prompt:**

```bat
if not exist .env copy .env.example .env
```

Open **`.env`** in VS Code. Replace `paste_your_key_here` with **your own** Groq key from [Groq API Keys](https://console.groq.com/keys), then save:

```text
GROQ_API_KEY=paste_your_key_here
GROQ_MODEL=qwen/qwen3.8-27b
```

- The file name is exactly `.env`, not `.env.txt`. It must be beside `week06_common.py`.
- Put the key in `.env`, not in `.env.example`.
- Never share `.env` or your key, and never paste the key into code or `evidence.md`.

## 3. Record real observations { #evidence }

**What we do:** Make one file for your notes and results.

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

**What we do:** Learn the four actions you repeat in every practical.

For each practical: **predict** what will happen, **run** the program, **inspect** the printed path, and **explain** why that path occurred. A correct-looking answer does not prove the program followed the expected route; show the actual path.

**Start:** [24 · Introduction to LangGraph](week-6-introduction.md).

*Based on [HF Unit 2.3](https://huggingface.co/learn/agents-course/en/unit2/langgraph/introduction). This local adaptation uses original fictional practice data. See the starter's `NOTICE.md`.*
