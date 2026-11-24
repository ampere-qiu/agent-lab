# Week 6 evaluation resolution

Source: `/Users/ampere/agent-course_t/week06-tester/WEEK6-FINDINGS.md` (2026-11-24).

## Addressed

- Removed nested node functions from required L26/L27 code; added a file layout and common-errors tables, including misleading NoneType errors.
- Removed the broad exception handlers so tracebacks retain file, line and error type. Wrong route labels are exercised as a regression case.
- Rebuilt L26 offline first in five blocks and L27 in six, with a run after every block. No argparse, unused model parser or Groq branches in required files. The parser and model wiring are taught in separate optional files.
- Printed request and return IDs and tested their agreement. Baseline tool checks assert 1358.0 and 200 g spinach as well as message order and a final answer. They intentionally fail on changed arithmetic and zero division.
- Missing tools-to-assistant edge is now detected even when counts remain 1/1.
- L25 predictions have answers and errors explain unknown nodes and missing visited. TypedDict does not insert defaults.
- All three email samples run explicitly, including urgent. The optional urgent challenge has a runnable worked solution that preserves spam priority.
- L27 introduces the key terms visibly and explains the fixed tools destination and implicit end. Offline supports exactly the supplied questions; unknown wording no longer silently selects the note tool.
- Offline TXT use and PNG independence are explicit. The starter transcript header now matches the supplied image (TRAINING & DINNER NOTE / MONDAY). Original reference Python programs remain unchanged.
- Tool errors are reported as failures, without a successful-computation suffix.
- Evidence headings are consistent. Added bilingual completion, Reflection prompts and a glossary; moved L24's quick concept table earlier.

## Deliberately unchanged

Per the user's instruction that students have already repeated the setup in previous weeks: no new Python-installation fallback, python3.11-missing tutorial, PowerShell setup track, environment-activation tutorial or path-selection walkthrough. Existing preparation commands and the path note remain.

## Verification

Both strict builds and 16 website checks. Fresh-starter assembly in both languages runs every required construction checkpoint, both baseline checkers, 13 behavior tests, the urgent worked solution, arithmetic edits that must fail the baseline checker, and a bad route that must expose a traceback. Optional live adapters use mock models; no real Groq calls are made. Original exercises have 7 regression checks alongside the 13 guided checks.
