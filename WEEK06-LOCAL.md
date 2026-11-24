# Week 6 local website extension

The existing Agent Lab website was copied from the local `agent-lab-update` checkout into `/Users/ampere/agent-course/agent-lab`. All earlier lesson and asset bytes were checked against that source. The working `/Users/ampere/agent-course/week06-exercises` project was not edited.

Added authored English and Japanese setup, Lesson 24 (observe a graph), and Lesson 25 (build the greeting graph in five stages). Both navigation files include Week 6. Lessons 26 and 27 now add the email-routing workflow and tool-using document agent in five and six offline construction blocks, respectively. The starter download contains dependencies, helper and fictional data, without completed programs or credentials.

## Build and preview

From this directory:

```bash
source .venv-week06-docs/bin/activate
python -m mkdocs build --strict
python -m unittest discover -s tests -v
python preview.py
```

The English build also builds Japanese through the existing bilingual hook.

- English: http://127.0.0.1:8003/week-6-learning-plan/
- Japanese: http://127.0.0.1:8003/ja/week-6-learning-plan/

To rebuild the student download after changing its sources:

```bash
python scripts/package_week06.py
```

Original navigation backups are in `backups/week06/`. No commit, push or deployment was performed.


## Lessons 26 and 27 — local extension

The working examples were copied to `my_email_graph.py` and `my_document_graph.py` and tested before the bilingual lesson pages were written. The original reference programs, fixtures, credentials and earlier evidence were preserved. The student ZIP remains free of completed solutions.

- Lesson 26: `docs/week-6-email-graph.md` and its Japanese counterpart.
- Lesson 27: `docs/week-6-tool-agent.md` and its Japanese counterpart.
- Both navigation files and Week 6 learning routes now link to these lessons.
- Each lesson starts with observations and predictions, introduces code in appendable blocks with collapsed explanations, runs offline, modifies one input, and records evidence.
- Groq and image extraction are optional live exercises; live model and vision availability were not tested.

For repeatable checks, use the **exercise** environment (it contains LangGraph):

```bash
/Users/ampere/agent-course/week06-exercises/.venv/bin/python scripts/verify_week06_lessons.py
```

This assembles code directly from each language edition using only the student ZIP, runs thirteen behavior tests plus incremental checkpoints per language, and checks both arithmetic modifications. These checks make no model requests.

The exercise folder also contains `check_my_email.py`, `check_my_tools.py`, and `tests/test_my_graphs.py`. Run the combined original and guided tests there:

```bash
.venv/bin/python -m unittest discover -s tests -v
```

Checked locally: both strict language builds; 16 website tests; 20 combined exercise tests; fresh-starter lesson assembly in both languages. No push or publication was performed.


## Evaluation fixes

The required Lesson 26 and 27 files now contain only offline code, with top-level node functions and runnable checkpoints. Optional live code lives in `my_email_groq.py` and `my_document_groq.py` and is constructed separately on the web pages. Run each file directly, without the old --mode/--case/--task switches. Original reference programs retain their existing interfaces.

Error tracebacks are preserved. Requests and returns print IDs; value checks reject changed and zero-division results; summaries warn when the tool-to-assistant return edge is absent. Both live adapters are tested with mocked models only. See WEEK6-EVALUATION-RESOLUTION.md for the finding-by-finding disposition.
