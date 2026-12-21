# -*- coding: utf-8 -*-
import os, sys, io, json
sys.path.insert(0, os.path.dirname(__file__))
from data_official import REPO

Q = os.path.join(REPO, 'QUIZ_SYSTEM')
os.makedirs(Q, exist_ok=True)
os.makedirs(os.path.join(Q, 'results'), exist_ok=True)

d = json.load(io.open(os.path.join(REPO.replace('ICAR_ASRB_2026_COMPLETE_PREPARATION',''), '_research', 'syllabus_clean.json'), encoding='utf-8')) if False else json.load(io.open(os.path.join('..','_research','syllabus_clean.json') if False else os.path.join(REPO, '..', '_research', 'syllabus_clean.json'), encoding='utf-8'))

topics = []
for g in d['groups']:
    code = g['code']
    k = 0
    for p in g.get('pre', []):
        k += 1
        tid = 'G%s-P%02d' % (code, k)
        text = (p.get('text') or '').strip()
        title = text[:90].replace('\n',' ') + ('…' if len(text) > 90 else '')
        topics.append({'id': tid, 'group': code, 'group_name': g['name'], 'kind': 'preliminary', 'seq': k, 'title': title, 'full_text': text, 'status': 'pending'})
    for u in g.get('units', []):
        k += 1
        tid = 'G%s-U%02d' % (code, k - len(g.get('pre', [])))
        # simpler: sequential within group including pre
        tid = 'G%s-T%02d' % (code, k)
        text = (u.get('text') or '').strip()
        title = text[:90].replace('\n',' ') + ('…' if len(text) > 90 else '')
        topics.append({'id': tid, 'group': code, 'group_name': g['name'], 'kind': 'unit', 'seq': k, 'title': title, 'full_text': text, 'status': 'pending'})

# progress.json
progress = {
  'meta': {
    'system': 'ICAR-ASRB 2026 syllabus quiz system',
    'questions_per_topic': 15,
    'kinds': ['MCQ', 'True/False', 'Fill-in-the-blank', 'Match the following', 'Short answer', 'Scenario/case', 'Assertion-Reason', 'Numerical', 'Definition', 'Comparison', 'Application', 'Analysis', 'Evaluation', 'Synthesis', 'Recall'],
    'status_legend': {'done': '✅ (tick)', 'pending': '🔴 (red circle)'},
    'total_topics': len(topics),
    'created': '2026-12-21',
  },
  'topics': topics,
}
io.open(os.path.join(Q, 'progress.json'), 'w', encoding='utf-8').write(json.dumps(progress, indent=2, ensure_ascii=False))

# syllabus_topics.md
md = '# Syllabus Topics — Quiz System Index\n\n'
md += '> Each topic gets **15 quiz questions** of different kinds (see `kinds` in `progress.json`). Status: ✅ done (with score) / 🔴 pending. Update via the `/generate-test` skill.\n\n'
byg = {}
for t in topics:
    byg.setdefault(t['group'], []).append(t)
for code in sorted(byg):
    gname = byg[code][0]['group_name']
    md += '## Group %s — %s\n\n' % (code, gname)
    md += '| # | Topic ID | Kind | Status | Title (opening text of the syllabus block) |\n|---|---|---|---|---|\n'
    for i, t in enumerate(byg[code], 1):
        md += '| %d | `%s` | %s | 🔴 | %s |\n' % (i, t['id'], t['kind'], t['title'])
    md += '\n'
io.open(os.path.join(Q, 'syllabus_topics.md'), 'w', encoding='utf-8').write(md)

io.open(os.path.join(Q, 'README.md'), 'w', encoding='utf-8').write('''# Quiz System — ICAR-ASRB 2026 (T-3 & T-4)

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
- `results/` — one JSON file per attempted topic (`<topic_id>.json`).
- `README.md` — this file.

## Status legend
- ✅ (tick) = topic quiz completed and saved (score recorded).
- 🔴 (red circle) = topic not yet attempted.

Progress is tracked in BOTH `progress.json` and `syllabus_topics.md`. The `/generate-test` skill keeps them in sync.
''')
print('topics', len(topics))
