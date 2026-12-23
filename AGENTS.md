# AGENTS.md — Operating Instructions for Any Agent in This Repository

This repository is an offline research/preparation repository for the **ICAR-ASRB Centralized Combined Examination 2026 (T-3 and T-4)**. Research cut-off: **20 December 2026**.

## 1. Read the brain first
Before doing anything, read `.opencode/brain.md`. It contains the project identity, verified facts, repository structure, source registers, conventions, environment notes, git state, and a session log. Treat it as the single source of truth for "where we are."

## 2. Mandatory: update the brain at the end of every response
At the end of **every** response (whether you changed files or just answered a question), you MUST:
1. Open `.opencode/brain.md`.
2. Refresh any fact that changed (status, counts, dates, decisions, new sources, new gaps).
3. Append a new dated line to the "Session log" section describing what you did and the outcome.
4. Save the file.

If you did not change anything, still append a one-line session-log entry noting the interaction (e.g., "Answered question about X; no file changes.").

## 3. Keep it in git (mandatory)
After updating `.opencode/brain.md` (and any other files you changed):
1. `git add -A` (`.gitignore` already excludes `_research/venv/` — never commit the venv).
2. `git commit -m "<concise description of what changed>"`.
3. `git push origin main`.
4. Verify with `git fetch origin` + compare `git log --oneline -1` and `git log --oneline origin/main -1`.

Do not leave uncommitted changes at the end of a response. Do not claim work is "pushed" unless you verified remote == local.

## 4. Conventions (do not violate)
- NEVER fabricate dates, timings, PYQs, links, or documents. Use status labels: OFFICIALLY CONFIRMED / TENTATIVE / NOT ANNOUNCED / HISTORICAL REFERENCE.
- Do not label unofficial/coaching/memory-based papers as official PYQs; do not download pirated or paid copyrighted material.
- Preserve earlier official notifications (never overwrite without retaining the original copy).
- Keep study material / practice MCQs clearly labelled original/AI-generated where not official.
- Do not claim "top-200 MCQs based on PYQ evidence"; do not guarantee 90%+; do not claim T-4 PYQs exist; do not claim monitoring is active.
- Syllabus OM dated 28.09.2026 is common to T-3 and T-4 — do not invent a separate T-4 syllabus.
- Mains negative marking = 1 mark per wrong answer (one-third of 3); document the wording ambiguity.
- T-3 and T-4 share one preliminary paper; Mains is functional-group-specific; T-4 has vacancies only in A, B, C, D, J.
- AgriDots 2016 reconstruction is a different question set (classification D) — excluded from all counts.
- Research cut-off everywhere: 20 December 2026.

## 5. Environment
- Python venv: `_research/venv/Scripts/python.exe` (requests, bs4, pymupdf, pypdf, reportlab, openpyxl, xlsxwriter, docx, PIL). Global pip unavailable.
- Use `curl.exe -k` where host TLS cert expired (asrb.gov.in, icar-crida.res.in); asrb.org.in unreachable.
- PowerShell has no heredoc — write temp `.py` files with the write tool and run them; set `$env:PYTHONIOENCODING='utf-8'` before printing Unicode.
- ReportLab tables fail (LayoutError) if one cell text is huge — split long lists into one row per item.

## 6. If asked to add automatic monitoring
Create a real recurring check first (automation tool), then claim it is active. Until then, state clearly that no monitoring exists and point to `Update_History.xlsx` ("Monitoring Status").

## 6b. Quiz system (15-question syllabus quizzes)
A quiz system lives in `ICAR_ASRB_2026_COMPLETE_PREPARATION/QUIZ_SYSTEM/`:
- `syllabus_topics.md` — 101 topics: 4 Paper-1 (Preliminary) subject topics (P1-GK, P1-ENG, P1-QA, P1-AGRI) + 97 functional-group/Mains topics (Groups A–J), each gets 15 questions of 15 different kinds. Status: ✅ done (with score) / 🔴 pending.
- User's path: functional group J (Information Technology), applied for both T-3 and T-4; currently preparing Paper 1 (Preliminary). Paper 2 (Mains) later.
- `progress.json` — machine-readable progress (topic id, group, title, status, score, date, result_file, weak_points).
- `results/` — one JSON result file per attempted topic (`<topic_id>.json`), schema in `QUIZ_SYSTEM/README.md`.
- `/generate-test` skill (`.opencode/skills/generate-test/SKILL.md`) drives it: asks the topic, shows ✅/🔴 progress, generates the 15-question test, accepts results in JSON, saves via `build/quiz_save_result.py`, updates progress + index, commits and pushes.
- Helper: `build/quiz_save_result.py <topic_id> <result_json_path>` updates `progress.json` and `syllabus_topics.md` (replaces 🔴 with ✅ + score).
- Full-subject daily quiz exports (ExamForge, 60 Q across GK/English/QA/Agriculture) are archived in `QUIZ_SYSTEM/daily_quiz_results/` with an analysis markdown; they do NOT mark any of the 101 syllabus topics ✅ or alter `progress.json` counts.
- Each topic = 15 questions; a topic is marked ✅ only after a result JSON is saved and verified. Pending topics stay 🔴.
- **Test output format is fixed JSON** (standard test schema: schemaVersion, id, version, title, description, category, subject, difficulty, durationSeconds, passingMarks, totalMarks, negativeMarking, shuffleQuestions, shuffleOptions, scoring, language, tags, sections[].questions[] with id/prompt/explanation/marks/difficulty/tags/type/options/correctOptionId). Save generated tests to `QUIZ_SYSTEM/tests/<topic_id>.json` and print them. Never output markdown tests.
- **Difficulty ratio (MANDATORY): 7 Hard, 4 Medium, 3 Easy per 15 questions** (ratio 7:4:3; scale for larger pools). Trap-heavy style per `07_PYQ_ANALYSIS/Traps_And_Hard_Questions_Analysis_2016.md` (NOT/EXCEPT, near-similar options, unit traps, superlatives, AR with non-explanation, scenario traps, numerical extra step, matching swapped pair, adjacent-term recall). Hard questions need a plausible distractor and two-step reasoning.
- When running a quiz, follow the skill steps; ground every question in the official syllabus text; never fabricate.

## 6c. Prelims Revision Digest (dated revision PDFs from shared quiz results)
Lives in `ICAR_ASRB_2026_COMPLETE_PREPARATION/14_PRELIMS_REVISION_DIGEST/` (name is "Prelims Revision Digest", **not** "daily newsletter"):
- Files: `Prelims_Revision_Digest_<YYYY-MM-DD>.pdf`, `source/<YYYY-MM-DD>.json` (all entries for that date, in order), `README.md`. Generator: `_research\venv\Scripts\python.exe build\gen_prelims_digest.py <YYYY-MM-DD>` (uses `docgen.build_pdf`; block grammar in the digest README).
- Trigger: whenever the user shares a quiz result (ExamForge daily 60-Q export or similar) or asks for revision material. Build: error map from the shared result (wrong + blank questions only), Focus Zones for the weak topics **and the topics around them** (same fact/formula family likely asked next), vocabulary/grammar/formula cards, a self-test with answer key, and a "syllabus-linked reading" section of GK + Agriculture news items **verified against official PIB (Release ID + date), ICAR, RBI or ISRO/DoS releases** listed with sources. Only official Paper-I syllabus scope; exam-logistics news stays in the official folders.
- **Same date as an existing PDF** → append a new object to `entries` in that date's source JSON and rerun the generator: the same PDF is rebuilt with earlier pages kept in order and the new material placed at the END as `APPENDED UPDATE n`. Never delete/reorder earlier entries.
- **New date** → new source JSON + new PDF (new `file_stem`); never overwrite an earlier date's PDF.
- After each build: append/refresh rows in `12_SOURCE_REGISTER/Download_Register.xlsx` → "Generated Deliverables" (path relative to the prep folder; update size if the same-date PDF changed), update `.opencode/brain.md`, run `build/validate.py --zip`, then `git add -A`, commit, `git push origin main` and verify remote == local. Reply with the GitHub **folder** link (not the PDF link): `https://github.com/RajanCodesDev/ASRB_T3_T4/tree/main/ICAR_ASRB_2026_COMPLETE_PREPARATION/14_PRELIMS_REVISION_DIGEST`.
- Do **not** rerun `build/gen_registers.py` for this (it would overwrite manual register edits such as the SRC-14/23.12.2026 addendum and later inventory rows) — edit the workbook directly with openpyxl.
- Every digest is **original AI-assisted revision material**, not an official ASRB/ICAR publication; no fabricated facts, dates or PYQs. It does not change the 101-topic quiz status (`progress.json`).

## 7. Answering style:
- Be clear and concise; use clear file paths.
- Do not reproduce `<background-result>` XML or internal tool noise in user-facing output.
- Distinguish confirmed facts from tentative/unannounced/historical.
- When in doubt about a fact, check the official source or record it as NOT ANNOUNCED / UNRESOLVED rather than guessing.