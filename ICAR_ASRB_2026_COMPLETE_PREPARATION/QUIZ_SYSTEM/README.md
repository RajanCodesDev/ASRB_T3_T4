# Quiz System — ICAR-ASRB 2026 (T-3 & T-4)

A systematic quiz system over the **entire official syllabus** (ICAR OM dated 28.09.2026).

## How it works
1. The full syllabus is broken into **97 topics** (preliminary blocks + numbered units across Groups A–J), listed in `syllabus_topics.md` and `progress.json`.
2. **Each topic gets exactly 15 quiz questions** of different kinds (MCQ, True/False, fill-in-the-blank, match-the-following, short answer, scenario/case, assertion-reason, numerical, definition, comparison, application, analysis, evaluation, synthesis, recall).
3. Run the **`/generate-test`** skill: it asks you for the topic, generates the 15-question quiz in test format, and you answer.
4. You return your answers/results to the agent in **JSON format** (see schema below). The agent saves the result to `results/<topic_id>.json` and marks the topic ✅ with its score in `progress.json` and `syllabus_topics.md`.
5. Topics not yet attempted stay 🔴.

## Result JSON schema (what you give back)
```json
{
  "topic_id": "G-A-T03",
  "topic_title": "short title",
  "date": "YYYY-MM-DD",
  "total_questions": 15,
  "attempted": 15,
  "correct": 12,
  "score_percent": 80.0,
  "time_taken_minutes": 20,
  "answers": [
    {"q": 1, "your_answer": "A", "correct_answer": "B", "correct": false, "note": "optional"},
    ...
  ],
  "weak_points": ["..."],
  "next_revision_date": "YYYY-MM-DD"
}
```

## Files
- `syllabus_topics.md` — topic index with ✅/🔴 status.
- `progress.json` — machine-readable progress (topics, status, scores).
- `tests/` — generated 15-question quizzes in the standard JSON test schema (`<topic_id>.json`), one per topic attempt. This is the format every generated test must use.
- `results/` — one result JSON file per attempted topic (`<topic_id>.json`), schema below.
- `daily_quiz_results/` — full-subject daily quiz exports (60 Q, 4 sections) and analyses; these are **not** topic tests and do not change `progress.json` status. The revision PDF built from each shared result is in `../14_PRELIMS_REVISION_DIGEST/` (see its README).
- `README.md` — this file.

## Status legend
- ✅ (tick) = topic quiz completed and saved (score recorded).
- 🔴 (red circle) = topic not yet attempted.

Progress is tracked in BOTH `progress.json` and `syllabus_topics.md`. The `/generate-test` skill keeps them in sync.
