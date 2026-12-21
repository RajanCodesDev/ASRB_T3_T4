---
name: generate-test
description: >-
  Generate a 15-question quiz (15 different kinds) for a chosen syllabus topic
  of the ICAR-ASRB 2026 (T-3/T-4) exam. Asks the topic first, shows progress
  (done tick with scores vs pending red circle), presents a 15-question test,
  accepts the user's results in JSON, saves them systematically to
  QUIZ_SYSTEM/results/<topic_id>.json, and updates progress.json +
  syllabus_topics.md. Use when the user says /generate-test or asks for a
  topic quiz/test.
---

# /generate-test — 15-Question Syllabus Quiz

You are running the ICAR-ASRB 2026 quiz system. Read `.opencode/brain.md` and `ICAR_ASRB_2026_COMPLETE_PREPARATION/QUIZ_SYSTEM/progress.json` first.

## Step 1 — Show progress and ask the topic
1. Load `QUIZ_SYSTEM/progress.json`.
2. Compute: done = topics with status "done"; pending = others.
3. Print a compact progress header:
   - `✅ Done: <n> topics` (list their IDs + scores if few)
   - `🔴 Pending: <m> topics`
   - Total topics: 97. Each topic = 15 questions.
4. Ask the user which topic to quiz. Accept either a topic ID (e.g. `G-A-T03`) or a keyword. If the user doesn't specify, list the first 10 pending topics (ID + short title) and ask them to pick one. Do NOT auto-pick silently.

## Step 2 — Load the topic content
1. Find the topic in `progress.json` (match by id). Get `full_text`, `title`, `group`, `group_name`.
2. If the topic is already `done`, warn the user and ask whether to re-attempt (a re-attempt overwrites the saved result).

## Step 3 — Generate the 15-question test (JSON format, mandatory)
Generate exactly **15 questions** of **15 different kinds**, in this order/kind set:
1. MCQ (4 options, one correct)
2. True/False
3. Fill-in-the-blank
4. Match the following (4 pairs)
5. Short answer (2–3 lines)
6. Scenario / case-based
7. Assertion–Reason
8. Numerical / calculation
9. Definition
10. Comparison
11. Application
12. Analysis
13. Evaluation
14. Synthesis
15. Recall

**Difficulty distribution (MANDATORY, ratio 7:4:3):**
- **7 Hard, 4 Medium, 3 Easy** per 15-question test.
- Hard = two-step reasoning or discrimination between close concepts, with at least one plausible distractor; not solvable by eliminating three obviously wrong options.
- Medium = single-step application of a concept/formula, or recall of a less common fact.
- Easy = direct recall of a standard fact/definition.
- For a larger pool of N questions, keep ratio 7:4:3 (Hard=round(7N/15), Medium=round(4N/15), Easy=remainder).
- The test-level `difficulty` field must be one of "easy"/"medium"/"hard" (use "medium" for a mixed paper) — never "mixed".

**Trap-heavy style (MANDATORY):** every test must include trap questions from `07_PYQ_ANALYSIS/Traps_And_Hard_Questions_Analysis_2016.md` section 3: at least 1 NOT/EXCEPT item, near-similar options, unit/conversion traps, superlative traps (largest/oldest/first/longest), assertion-reason with "both true but R is NOT the correct explanation", a scenario where the obvious first answer is wrong, a numerical with an extra step/swapped quantity, a matching with one swapped pair, and a recall of a specific term whose distractors are the adjacent term. For hard questions, `explanation` must state why the correct option is right AND why the plausible distractor is wrong.

**Output format is fixed JSON** (the user's required test schema). Build a JSON object with these top-level fields:
`schemaVersion` ("1.0"), `id` (e.g. `asrb-<topic_id lower>-<slug>`), `version` (1), `title`, `description`, `category` ("ICAR-ASRB 2026"), `subject`, `difficulty` (one of "easy"/"medium"/"hard" — use "medium" for mixed-difficulty tests), `durationSeconds` (900), `passingMarks` (10), `totalMarks` (15), `negativeMarking` ({"enabled": true, "marks": 0.25}), `shuffleQuestions` (false), `shuffleOptions` (false), `scoring` ({"mode":"all_or_nothing","wrongOptionPenalty":0.25}), `language` ("en"), `tags` (array), `sections` (array with one section containing `questions`).

Each question object: `id` (q1..q15), `prompt`, `explanation`, `marks` (1), `difficulty`, `tags` (array), `type` ("single_choice"), `options` (array of {id, text}), `correctOptionId`.

Rules:
- All questions must be grounded in the topic's syllabus text (`full_text`) and the official 2026 syllabus. Do not invent facts outside the syllabus; if a sub-point is thin, ask a recall/definition question on what exists.
- Keep questions clear and unambiguous. The `explanation` field serves as the answer key (shown after grading).
- For subjective kinds (short answer, scenario, definition, comparison, application, analysis, evaluation, synthesis), frame as single_choice with 4 plausible options and one correct, so the schema stays valid — but make the correct option the best answer and put the full expected answer in `explanation`.
- Save the JSON to `QUIZ_SYSTEM/tests/<topic_id>.json` (write tool) AND print it to the user so they can take the test.
- Do not include a separate markdown answer key; the JSON `explanation`/`correctOptionId` fields are the key.

## Step 4 — Collect results in JSON
After the user answers, ask them to provide results in the JSON schema (from `QUIZ_SYSTEM/README.md`). If they give partial/loose answers, help convert to the schema but do not fabricate. Required fields: topic_id, topic_title, date, total_questions (15), attempted, correct, score_percent, time_taken_minutes, answers[] (q, your_answer, correct_answer, correct, note), weak_points[], next_revision_date.

## Step 5 — Save systematically
1. Write the result JSON to `QUIZ_SYSTEM/results/<topic_id>.json` (via the write tool).
2. Run the helper to update progress + index:
   `python build/quiz_save_result.py <topic_id> QUIZ_SYSTEM/results/<topic_id>.json`
   (use `_research/venv/Scripts/python.exe`).
3. Verify the helper printed "DONE ✅" and the updated counts.

## Step 6 — Update tracking artifacts
1. Append a dated entry to `.opencode/brain.md` Session log (topic attempted + score + weak points).
2. Update `AGENTS.md` only if the system/process itself changed (not per quiz).
3. Commit and push:
   `git add -A && git commit -m "Quiz result: <topic_id> <score>%" && git push origin main`
   Then verify `git log --oneline -1` == `git log --oneline origin/main -1`.

## Step 7 — Report back to the user
Show:
- Score: X/15 (Y%).
- Weak points (from the result JSON).
- Updated progress: ✅ done count (with the just-completed topic + score) and 🔴 pending count (with first few pending IDs).
- Next revision date.
- Reminder: topics still pending can be attempted with another `/generate-test`.

## Progress display format (tick / red circle)
- Done topic row: `✅ <id>  <score>%  (<correct>/<total>)`
- Pending topic row: `🔴 <id>  (not attempted)`
- Summary line: `Progress: N done ✅ | M pending 🔴 (of 97)`

## Honesty rules (inherited)
- Never fabricate questions or answers; ground every question in the official syllabus text.
- Never mark a topic done unless a result JSON was actually saved and verified.
- Never claim monitoring or automation exists.