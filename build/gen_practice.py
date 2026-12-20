# -*- coding: utf-8 -*-
"""Generate 09_PRACTICE_QUESTIONS: original AI practice MCQs, mock tests, explanations."""
import os, sys, io
sys.path.insert(0, os.path.dirname(__file__))
from docgen import render_md
from data_official import REPO, RESEARCH_DATE_LONG
from content_mcq_prelims import GK, ENGLISH, QUANT, AGRI
from content_mcq_mains import MAINS

P09 = os.path.join(REPO, '09_PRACTICE_QUESTIONS')
SUB = 'ORIGINAL AI-GENERATED PRACTICE - NOT official questions, NOT previous-year questions | Prepared ' + RESEARCH_DATE_LONG

def W(rel, text):
    p = os.path.join(P09, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(text)

def R(md, rel_md, rel_pdf, title):
    render_md(md, os.path.join(P09, rel_pdf), os.path.join(P09, rel_md), title=title, subtitle=SUB)

def qline(n, item):
    q, opts, ans, ex = item
    return '**%d.** %s (A) %s (B) %s (C) %s (D) %s' % (n, q, opts[0], opts[1], opts[2], opts[3])

def qblock(items, start=1):
    return '\n'.join(qline(start + i, it) for i, it in enumerate(items))

def keytable(items, start=1):
    letters = 'ABCD'
    rows = ['| Q | Ans | Q | Ans | Q | Ans | Q | Ans | Q | Ans |', '|---|---|---|---|---|---|---|---|---|---|']
    cells = ['%d | **%s**' % (start + i, letters[it[2]]) for i, it in enumerate(items)]
    for k in range(0, len(cells), 5):
        chunk = cells[k:k + 5]
        chunk += [''] * (5 - len(chunk))
        rows.append('| ' + ' | '.join(chunk) + ' |')
    return '\n'.join(rows)

def explines(items, start=1):
    letters = 'ABCD'
    out = []
    for i, it in enumerate(items):
        out.append('**%d. (%s)** %s' % (start + i, letters[it[2]], it[3]))
    return '\n'.join(out)

HEADER = ('> **PROVENANCE AND HONESTY LABEL:** Every question in this file is an **original AI-generated practice question** written for this repository. It is **NOT** an official ASRB/ICAR question, **NOT** a previous-year question and **NOT** reproduced from any coaching material or paid book. The style follows the official 2026 syllabus and pattern only. Do not treat these as PYQs.\n')

# ---------------------------------------------------------------- Prelims subject files
SUBJECTS = [('GK', 'General Knowledge', 'General_Knowledge', GK), ('ENG', 'General English', 'General_English', ENGLISH),
            ('QA', 'Quantitative Aptitude', 'Quantitative_Aptitude', QUANT), ('AGRI', 'General Agriculture', 'General_Agriculture', AGRI)]
for code, name, folder, items in SUBJECTS:
    assert len(items) == 50, (code, len(items))
    md = '# %s - 50 Original Practice MCQs (Preliminary Paper-I)\n\n' % name + HEADER
    md += '**Section:** %s | **Questions:** 50 | **Suggested time:** 30 minutes (0.6 min/question, same pace as the 60-minute, 100-question Prelims) | **Marking:** +1 correct, -0.25 wrong (official 2026 Prelims rule)\n\n' % name
    md += '## Questions\n\n' + qblock(items) + '\n\n## Answer Key\n\n' + keytable(items) + '\n\n## Explanations\n\n' + explines(items) + '\n'
    R(md, 'Preliminary_MCQ/%s_Practice_50_Questions_Original_AI.md' % folder, 'Preliminary_MCQ/%s_Practice_50_Questions_Original_AI.pdf' % folder,
      '%s - 50 Original Practice MCQs (AI-generated, not PYQs)' % name)

# combined 200
md = '# Preliminary Paper-I - 200 Original Practice MCQs (50 x 4 sections)\n\n' + HEADER
md += ('**Pattern followed:** 25 questions each from General Knowledge, General English, Quantitative Aptitude and General Agriculture (official 2026 Prelims has 100 questions in 60 minutes). This bank has 50 per section, i.e. **two full mock tests** (Mock 01 = questions 1-25 of each section; Mock 02 = questions 26-50 of each section; see `../Mock_Tests/`).\n\n'
       '**Marking:** +1 for correct, -0.25 for wrong, no rounding of fractional marks (official 2026 Prelims rule).\n\n'
       '| Part | Section | Questions in this file | Suggested time |\n|---|---|---|---|\n'
       '| A | General Knowledge | 1-50 | 30 min |\n| B | General English | 51-100 | 30 min |\n| C | Quantitative Aptitude | 101-150 | 30 min |\n| D | General Agriculture | 151-200 | 30 min |\n\n'
       '## Part A - General Knowledge (Q1-50)\n\n' + qblock(GK, 1) +
       '\n\n## Part B - General English (Q51-100)\n\n' + qblock(ENGLISH, 51) +
       '\n\n## Part C - Quantitative Aptitude (Q101-150)\n\n' + qblock(QUANT, 101) +
       '\n\n## Part D - General Agriculture (Q151-200)\n\n' + qblock(AGRI, 151) +
       '\n\n## Answer Key (all 200)\n\n### Part A - General Knowledge\n\n' + keytable(GK, 1) +
       '\n\n### Part B - General English\n\n' + keytable(ENGLISH, 51) +
       '\n\n### Part C - Quantitative Aptitude\n\n' + keytable(QUANT, 101) +
       '\n\n### Part D - General Agriculture\n\n' + keytable(AGRI, 151) +
       '\n\n## Explanations are in `../Answer_Explanations/` (and at the end of each subject file).\n')
R(md, 'Preliminary_MCQ/Prelims_Practice_MCQ_200_Questions_Original_AI.md', 'Preliminary_MCQ/Prelims_Practice_MCQ_200_Questions_Original_AI.pdf',
  'Preliminary Paper-I - 200 Original Practice MCQs (AI-generated, not PYQs)')

# explanations-only consolidated file
md = '# Preliminary Paper-I - Answer Key and Explanations for the 200 Original Practice MCQs\n\n' + HEADER
md += 'Question numbers correspond to `../Preliminary_MCQ/Prelims_Practice_MCQ_200_Questions_Original_AI.pdf` (GK 1-50, English 51-100, Quant 101-150, Agriculture 151-200).\n\n'
for (code, name, folder, items), start in zip(SUBJECTS, (1, 51, 101, 151)):
    md += '## %s (Q%d-%d)\n\n' % (name, start, start + 49) + keytable(items, start) + '\n\n' + explines(items, start) + '\n\n'
R(md, 'Answer_Explanations/Prelims_200_Answer_Key_And_Explanations_Original_AI.md', 'Answer_Explanations/Prelims_200_Answer_Key_And_Explanations_Original_AI.pdf',
  'Prelims 200 Original Practice MCQs - Answer Key and Explanations (AI-generated)')

# ---------------------------------------------------------------- mock tests
def mock_md(mock_no, ranges, seed_note):
    parts = []
    sections = [('Part A - General Knowledge (Q1-25)', GK, ranges[0]), ('Part B - General English (Q26-50)', ENGLISH, ranges[1]),
                ('Part C - Quantitative Aptitude (Q51-75)', QUANT, ranges[2]), ('Part D - General Agriculture (Q76-100)', AGRI, ranges[3])]
    n = 1
    key_md = ''
    for title, items, (a, b) in sections:
        sel = items[a:b]
        parts.append('## %s\n\n' % title + qblock(sel, n))
        key_md += '### %s\n\n' % title + keytable(sel, n) + '\n\n' + explines(sel, n) + '\n\n'
        n += len(sel)
    md = '# Prelims Full-Length Mock Test %02d (100 Questions, 60 Minutes) - ORIGINAL AI PRACTICE\n\n' % mock_no + HEADER
    md += ('**How to attempt:** 100 questions, 60 minutes, +1 for each correct answer, **-0.25 for each wrong answer**, no rounding of fractional marks (official 2026 Prelims rule). Attempt in one sitting, mark guessed answers, then score.\n\n'
           '**Source of questions:** %s\n\n' % seed_note +
           '**Sections:** General Knowledge 25 | General English 25 | Quantitative Aptitude 25 | General Agriculture 25 (same section order as the official 2026 Prelims Paper-I).\n\n'
           '## Instructions\n- Do not look at the answer key until the 60 minutes are over.\n- Recommended order: the sections you are strongest in first, but keep the overall average at 0.6 minute per question.\n- Use the decision rule: attempt if you can eliminate at least one option with confidence; skip blind guesses (break-even is 25% success).\n\n'
           '## Questions\n\n' + '\n\n'.join(parts) + '\n\n## Answer Key and Explanations\n\n' + key_md +
           '## Score record\n\n| Attempt | Date | Correct | Wrong | Unattempted | Score = Correct - 0.25 x Wrong | Accuracy on attempted | Weak topics to revise |\n|---|---|---|---|---|---|---|---|\n|  |  |  |  |  |  |  |  |\n')
    return md

for no, rng, note in ((1, [(0, 25)] * 4, 'Mock 01 uses questions 1-25 of each section from the 200-question bank (`../Preliminary_MCQ/`).'),
                      (2, [(25, 50)] * 4, 'Mock 02 uses questions 26-50 of each section from the 200-question bank (`../Preliminary_MCQ/`).')):
    R(mock_md(no, rng, note), 'Mock_Tests/Prelims_Mock_Test_%02d_100Q_Original_AI.md' % no, 'Mock_Tests/Prelims_Mock_Test_%02d_100Q_Original_AI.pdf' % no,
      'Prelims Full-Length Mock Test %02d (100 Q, 60 min) - AI-generated practice' % no)

W('Mock_Tests/README.md', '''# Mock Tests (09_PRACTICE_QUESTIONS/Mock_Tests)

All tests here are **ORIGINAL AI-GENERATED PRACTICE** built from the 200-question bank in `../Preliminary_MCQ/`. None is an official paper or a previous-year paper.

| File | Type | Questions | Time | Marking | Composition |
|---|---|---|---|---|---|
| `Prelims_Mock_Test_01_100Q_Original_AI.pdf` | Full-length Prelims mock | 100 | 60 min | +1, -0.25 | 25 each: GK Q1-25, English Q1-25, Quant Q1-25, Agriculture Q1-25 |
| `Prelims_Mock_Test_02_100Q_Original_AI.pdf` | Full-length Prelims mock | 100 | 60 min | +1, -0.25 | 25 each: GK Q26-50, English Q26-50, Quant Q26-50, Agriculture Q26-50 |
| Subject files in `../Preliminary_MCQ/` (first 25 or last 25 of each 50) | Sectional test | 25 | 15 min | +1, -0.25 | One section at a time |

## Score formulas (official 2026 rules)
- Prelims (Paper-I): **Score = Correct - 0.25 x Wrong** (out of 100; no rounding of fractional marks). Qualifying: UR 30%, EWS/OBC 25%, SC/ST/PwBD 20% (notification dated 11.11.2026).
- Mains (Paper-II): **Score = 3 x Correct - 1 x Wrong** (100 questions, 300 marks, 2 hours). The notification says "1/3 marks (i.e. 1 marks) will be deducted for each wrong answer"; one-third of the 3 marks = 1 mark per wrong answer. See `04_EXAM_PATTERN_AND_MARKING/T3/T4` for the wording ambiguity. Prelims marks do not count for merit (only for tie-breaking); merit is based on Mains aggregate.
- Mains sectional practice sets (10-15 questions per group in `../T3_Mains_MCQ/` and `../T4_Mains_MCQ/`) use the same Mains formula: 3 x Correct - 1 x Wrong.

## How many mocks to take
- Days 7 and 14 of the 30-day plan: sectional tests (25 + 25 questions, timed).
- Days 17 and 21: full-length Prelims Mock 01 and Mock 02, same time of day as your expected exam session.
- Days 25-26: re-attempt only wrong questions, and/or repeat a full mock to measure improvement.
- Mains: after each group's notes block, attempt that group's sectional set under timed conditions (about 1.2 min per question to mirror 100 Q in 120 min), then re-attempt after a week.
- Record every attempt in `11_TRACKERS_AND_DASHBOARD/Mock_Test_Tracker.xlsx` or the main workbook.
''')

# ---------------------------------------------------------------- Mains practice
GROUP_FOLDER = {'A': 'Agriculture', 'B': 'Animal_Science', 'C': 'Fisheries_Science', 'D': 'Social_Science_Home_Science',
                'E': 'Civil_Engineering', 'F': 'Agricultural_Engineering', 'G': 'Electrical_Engineering',
                'H': 'Electronics_Instrumentation_Engineering', 'I': 'Library_Information_Science', 'J': 'Information_Technology'}
T3_ORDER = list('ABCDEFGHIJ'); T4_ORDER = ['A', 'B', 'C', 'D', 'J']

def mains_group_md(g):
    d = MAINS[g]
    items = d['items']
    md = '# Mains Paper-II - Functional Group %s: %s - Sectional Practice Set (%d Questions) - ORIGINAL AI PRACTICE\n\n' % (g, d['name'], len(items)) + HEADER
    md += ('**Applicability:** T-3 vacancies %d; T-4 vacancies %d. %s\n\n' % (d['t3'], d['t4'], 'Available for both T-3 and T-4.' if d['t4'] else 'T-3 only; T-4 has no vacancies in this group, so there is no T-4 set for it.'))
    md += ('**Practice-set honesty note:** The real Mains paper has **100 questions x 3 marks = 300 marks in 120 minutes** for the chosen group, with -1 per wrong answer. This is a short **sectional practice set**, not a full-length mock; use it to test recall of core concepts and to identify weak blocks, then revise from the group notes and the official syllabus.\n\n'
           '**Marking:** +3 correct, -1 wrong. Suggested time: about %d minutes.\n\n' % (len(items) * 1)
           + '## Questions\n\n' + qblock(items) + '\n\n## Answer Key\n\n' + keytable(items) + '\n\n## Explanations\n\n' + explines(items) + '\n')
    return md

for g in T3_ORDER:
    d = MAINS[g]
    R(mains_group_md(g), 'T3_Mains_MCQ/T3_Mains_Group_%s_%s_Practice_Original_AI.md' % (g, GROUP_FOLDER[g]),
      'T3_Mains_MCQ/T3_Mains_Group_%s_%s_Practice_Original_AI.pdf' % (g, GROUP_FOLDER[g]),
      'T-3 Mains Group %s (%s) - Sectional Practice (AI-generated, not PYQs)' % (g, d['name']))

def compendium(letter, order, post):
    md = '# %s Mains Paper-II - Sectional Practice Sets for %s - ORIGINAL AI PRACTICE\n\n' % (post, 'All Ten Functional Groups (A-J)' if letter == 'T3' else 'Applicable Functional Groups (A, B, C, D, J)') + HEADER
    md += ('> **Reminder:** These are short sectional practice sets (%s questions per group), not full-length 100-question Mains mocks. The actual Mains paper is 100 questions x 3 marks = 300 marks in 120 minutes for the one group chosen in the application, with -1 per wrong answer.\n\n'
           % '/'.join(str(len(MAINS[g]['items'])) for g in order))
    for g in order:
        d = MAINS[g]
        md += '\n\n---\n\n# Group %s - %s (%d questions)\n\n**Vacancies:** T-3 %d; T-4 %d.\n\n## Questions\n\n' % (g, d['name'], len(d['items']), d['t3'], d['t4'])
        md += qblock(d['items']) + '\n\n## Answer Key\n\n' + keytable(d['items']) + '\n\n## Explanations\n\n' + explines(d['items']) + '\n'
    return md

R(compendium('T3', T3_ORDER, 'T-3'), 'T3_Mains_MCQ/T3_Mains_Sectional_Practice_Compendium_All_Groups_Original_AI.md', 'T3_Mains_MCQ/T3_Mains_Sectional_Practice_Compendium_All_Groups_Original_AI.pdf',
  'T-3 Mains Sectional Practice - All Groups A-J (AI-generated, not PYQs)')
for g in T4_ORDER:
    R(mains_group_md(g), 'T4_Mains_MCQ/T4_Mains_Group_%s_%s_Practice_Original_AI.md' % (g, GROUP_FOLDER[g]),
      'T4_Mains_MCQ/T4_Mains_Group_%s_%s_Practice_Original_AI.pdf' % (g, GROUP_FOLDER[g]),
      'T-4 Mains Group %s (%s) - Sectional Practice (AI-generated, not PYQs)' % (g, MAINS[g]['name']))
R(compendium('T4', T4_ORDER, 'T-4'), 'T4_Mains_MCQ/T4_Mains_Sectional_Practice_Compendium_Groups_A_B_C_D_J_Original_AI.md', 'T4_Mains_MCQ/T4_Mains_Sectional_Practice_Compendium_Groups_A_B_C_D_J_Original_AI.pdf',
  'T-4 Mains Sectional Practice - Groups A, B, C, D, J (AI-generated, not PYQs)')

W('README.md', '''# Practice Questions and Mock Tests (09)

**Everything in this folder is ORIGINAL, AI-GENERATED PRACTICE.** No question here is an official ASRB/ICAR question, a previous-year question, a memory-based paper or copied from coaching material. The questions were written for this repository to match the official 2026 syllabus and pattern. Do not cite them as PYQs.

| Folder | Content | Count |
|---|---|---|
| `Preliminary_MCQ/` | 4 subject files of 50 questions each (GK, English, Quantitative Aptitude, General Agriculture) + one combined 200-question file; each with answer key and explanations | 200 original MCQs |
| `Answer_Explanations/` | Consolidated answer key and explanation bank for the 200 Prelims questions | 200 explanations |
| `Mock_Tests/` | Prelims Full-Length Mock 01 (100 Q) and Mock 02 (100 Q), 60 min, +1 / -0.25; each with key, explanations and a score record; README with the Mains formula | 2 full-length mocks |
| `T3_Mains_MCQ/` | Sectional practice sets for all 10 functional groups A-J (Group A: 15 Q; B, C, D, J: 10 Q each; E, F, G, H, I: 10 Q each) + compendium; +3 / -1 | 105 original MCQs |
| `T4_Mains_MCQ/` | Sectional practice sets for the 5 T-4 groups A, B, C, D, J + compendium | 55 original MCQs |

## Number of tests you can sit
- **2 full-length Prelims mocks** (100 Q, 60 min) plus **8 sectional test options** (each 25-question block inside the 50-question subject files can be done as a 15-minute sectional test in two halves) - 10 timed-test options in all from the Prelims bank.
- **10 Mains sectional practice sets** for T-3 (one per group) and **5** for T-4 (A, B, C, D, J).
- Full-length **Mains** mocks (100 Q, 120 min per group) are not supplied because only 10-15 original questions per group are feasible here; assemble timed full-length practice from your group's official syllabus and notes, or repeat the sectional set under a 1.2-minute-per-question clock.

## Important honesty notes
- **Top-200 MCQs "based on PYQ evidence" are NOT claimed.** The 2016 evidence (see `../07_PYQ_ANALYSIS/`) supports only one historical paper; these 200+ MCQs are syllabus-based AI practice, not a reconstruction of past questions.
- The historical 2016 material is in `../05_PREVIOUS_YEAR_QUESTION_PAPERS/` and is clearly labelled there; do not confuse it with these practice sets.
- Verify every answer against a standard textbook if a doubt arises; AI-generated explanations can contain errors. Report/correct them in your own notes.
''')

print('prelims', len(GK), len(ENGLISH), len(QUANT), len(AGRI), 'mains total', sum(len(v['items']) for v in MAINS.values()))
