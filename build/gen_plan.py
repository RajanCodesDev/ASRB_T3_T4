# -*- coding: utf-8 -*-
"""Generate 10_30_DAY_STUDY_PLAN."""
import os, sys, io
sys.path.insert(0, os.path.dirname(__file__))
from docgen import render_md
from data_official import REPO, RESEARCH_DATE_LONG
from content_mcq_mains import MAINS

P10 = os.path.join(REPO, '10_30_DAY_STUDY_PLAN')
SUB = 'Original study plan prepared ' + RESEARCH_DATE_LONG + ' | Based on the official syllabus OM dated 28.09.2026 and notification dated 11.11.2026 | Not an official ASRB/ICAR publication | 90%+ is a target, not a guarantee'

def W(rel, text):
    p = os.path.join(P10, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(text)

def R(md, rel_md, rel_pdf, title):
    render_md(md, os.path.join(P10, rel_pdf), os.path.join(P10, rel_md), title=title, subtitle=SUB)

PHASES = [
 ('Days 1-7', 'Fundamentals and high-priority topics', 'Build the base in all four Prelims sections; map the Mains group syllabus and finish the first high-yield topic blocks.'),
 ('Days 8-14', 'Major syllabus completion and PYQs', 'Complete the remaining Prelims syllabus; use the historical 2016 paper as a diagnostic (old scheme, not a 2026 model); continue Mains blocks.'),
 ('Days 15-21', 'Technical preparation, mixed practice and mock tests', 'Finish the Mains block coverage; two full-length Prelims mocks with detailed analysis; mixed practice daily.'),
 ('Days 22-26', 'Intensive revision and full-length examinations', 'Four Mains revision passes; re-attempt wrong questions; timed sectional simulation; close weak topics.'),
 ('Days 27-30', 'Final revision, error analysis and examination strategy', 'Only rapid revision, one timed simulation, error-log review, exam-day logistics. No new topics after Day 27.'),
]

DAYS = [
 (1, 'P1', 'GK: Polity and Constitution | English: Grammar essentials - tenses, articles, prepositions', 'Group syllabus map + Block 1: Ecology, environment and climate change', '25 GK + 25 English', 'Create error log; learn 20 one-liners'),
 (2, 'P1', 'GK: History and national movement | Quant: Number system, simplification, percentage', 'Block 1 (contd.) + Block 2: Agro-climatic zones, cropping systems, organic farming', '25 GK + 25 Quant', 'Recite Day 1 notes'),
 (3, 'P1', 'GK: Indian geography (physiography, rivers, soils, climate) | English: Vocabulary - synonyms, antonyms, one-word substitution, spelling', 'Block 3: Agroforestry and forestry', '25 GK + 25 English', 'Recite Day 2 notes'),
 (4, 'P1', 'GK: Indian economy, banking and agriculture policy | Quant: Ratio, proportion, mixture, partnership, interest', 'Block 4: Weed science', '25 GK + 25 Quant', 'Recite Day 3 notes'),
 (5, 'P1', 'GK: General science and environment/ecology | English: Idioms, error spotting, sentence improvement', 'Block 5 (part 1): Soil science, soil fertility and nutrients', '25 GK + 25 English', 'Recite Day 4 notes'),
 (6, 'P1', 'GK: Static GK + current-affairs framework (awards, sports, days, organisations) | Quant: Time-speed-distance, trains, boats, time-work, pipes', 'Block 5 (part 2): INM and problem soils + Block 6: Irrigation and water management', '25 GK + 25 Quant', 'Recite Day 5 notes'),
 (7, 'P1', 'Revise Days 1-6 + sectional test: GK 25 + English 25 (30 min)', 'Block 6 (contd.) + weekly consolidation', 'Sectional test 50 Q', 'Sectional Set A (GK + English); weekly error-log review'),
 (8, 'P2', 'Quant: Geometry and mensuration | Agriculture: Agronomy - crops, cropping systems, package of practices', 'Block 7: Farm management, agricultural economics and marketing', '25 Quant + 25 Agriculture', 'Revise weak areas from the Day 7 test'),
 (9, 'P2', 'Quant: Trigonometry, statistics, data interpretation | Agriculture: Soil science and soil fertility', 'Block 8: Agricultural extension', '25 Quant + 25 Agriculture', 'Recite Day 8 notes'),
 (10, 'P2', 'English: Reading comprehension and grammar revision | Agriculture: Plant breeding, seed technology, biotechnology', 'Block 9: Agricultural engineering (for the non-engineering group)', '25 English + 25 Agriculture', 'Recite Day 9 notes'),
 (11, 'P2', 'GK: Polity and geography revision | Quant: Profit and loss, percentage (advanced)', 'Block 10: Genetics and cell biology', '25 GK + 25 Quant', 'Recite Day 10 notes'),
 (12, 'P2', 'GK: Economy and science & technology | English: Vocabulary and idioms revision', 'Block 11 (part 1): Plant breeding and biotechnology', '25 GK + 25 English', 'Recite Day 11 notes'),
 (13, 'P2', 'Agriculture: Horticulture, agroforestry, post-harvest, farm machinery, renewable energy | Quant: Mixed arithmetic', 'Block 11 (part 2) + Block 12: Plant physiology', '25 Agriculture + 25 Quant', 'Recite Day 12 notes'),
 (14, 'P2', 'PYQ practice: attempt the historical 2016 Part I (85 Q) from 05_PREVIOUS_YEAR_QUESTION_PAPERS under 2 hours and tag every question by topic', 'Block 12-13: Plant physiology and biochemistry', '85 historical Q + sectional test 50 Q', 'Sectional Set B (Quant + Agriculture); compare with 07_PYQ_ANALYSIS'),
 (15, 'P3', 'Agriculture: Agricultural economics, extension, acts, ICAR system | GK: one-liners revision', 'Block 13 (contd.) + Block 14: Plant pathology (part 1)', '50 mixed (GK + Agriculture)', 'Revise Day 14 errors'),
 (16, 'P3', 'Mixed practice: English 25 + Quant 25 | revise formula sheet', 'Block 14 (part 2): Plant pathology', '50 mixed (English + Quant)', 'Update error log; re-test wrong concepts'),
 (17, 'P3', 'PRELIMS FULL MOCK 1 (Prelims_Mock_Test_01, 100 Q, 60 min) + 90-minute analysis', 'Block 15: Entomology (part 1)', '100 mock Q', 'Record score in tracker; list weak topics'),
 (18, 'P3', 'Weak-area repair from Mock 1 (re-study + 25 Q)', 'Block 15 (part 2) + Block 16: Animal science and dairy', '50 Q (weak areas + Mains group set)', 'Mains sectional set for first-half blocks'),
 (19, 'P3', 'Mixed practice: GK 25 + Agriculture 25', 'Block 17: Fisheries + Block 18: Horticulture', '50 mixed', 'Recite one-liners: animal science and fisheries'),
 (20, 'P3', 'English 25 + Quant 25, timed at 0.6 minute per question', 'Mains sectional practice set for your group (09_PRACTICE_QUESTIONS) + review explanations', '50 Prelims + 10-15 Mains Q', 'Revise error log'),
 (21, 'P3', 'PRELIMS FULL MOCK 2 (Prelims_Mock_Test_02, 100 Q, 60 min) + 90-minute analysis', 'Block 19: Post-harvest technology + remaining blocks of your group (see T3/T4 track)', '100 mock Q', 'Record score in tracker; refine exam-day strategy'),
 (22, 'P4', 'Error-log revision + weak topics from Mocks 1-2; 25 GK + 25 Agriculture', 'Mains full revision pass 1 (Blocks 1-5)', '50 Q', 'Re-attempt wrong questions of Mock 1'),
 (23, 'P4', 'GK + Agriculture rapid revision; 25 English + 25 Quant', 'Mains full revision pass 2 (Blocks 6-10)', '50 Q', 'Formula sheet + one-liners'),
 (24, 'P4', 'English grammar rules + Quant formula sheet; sectional test (Quant 25 + English 25)', 'Mains full revision pass 3 (Blocks 11-15)', '50 Q', 'Re-attempt the group sectional set under time'),
 (25, 'P4', 'Prelims Mock 2 re-attempt (only wrong and marked questions) + 25 fresh mixed Q', 'Mains timed simulation: group sectional set in 20-30 min + rapid revision of Blocks 16-20', '50 Q + Mains set', 'Update weak-topic list'),
 (26, 'P4', 'Prelims mixed 50 Q at exam pace; review error log', 'Mains full revision pass 4 + group one-liners and definitions', '50 Q', 'Plan final 4 days; list must-recall facts'),
 (27, 'P5', 'Rapid revision: GK one-liners, English rules, Quant formulas, Agriculture one-liners', 'Group one-liners, definitions, scientists and institutions list; 10-15 light Mains Q', '25 Q (light)', 'Read the Last-7-Days strategy and exam-day instructions'),
 (28, 'P5', 'Timed sectional: GK 25 + Agriculture 25; review', 'Timed group sectional set + review; revisit the two weakest blocks', '50 Prelims + Mains set', 'Final error-log review'),
 (29, 'P5', 'Last full-length Prelims simulation (Mock 01 or 02 repeated; target 90+ out of 100) + analysis', 'Weak topics revision only; no new topics', '100 mock Q', 'Read admit-card instructions; prepare documents'),
 (30, 'P5', 'Light revision only: one-liners, formula sheet, last 12 months current affairs', 'Group one-liners and must-recall list', 'No new mock; 20 easy Q optional', 'Pack admit card, original photo ID and two photographs; sleep early'),
]
PHASE_LABEL = {'P1': PHASES[0], 'P2': PHASES[1], 'P3': PHASES[2], 'P4': PHASES[3], 'P5': PHASES[4]}

def esc_cell(x):
    return x.replace('|', '/')

def day_table():
    md = '| Day | Phase | Prelims focus (2 sessions) | Mains technical focus (default: Group A blocks) | MCQs / test | Revision / checklist |\n|---|---|---|---|---|---|\n'
    for day, ph, pre, main, mcq, rev in DAYS:
        md += '| %d | %s | %s | %s | %s | %s |\n' % (day, ph, esc_cell(pre), esc_cell(main), esc_cell(mcq), esc_cell(rev))
    return md

def phase_table():
    md = '| Phase | Days | Theme | What must be finished |\n|---|---|---|---|\n'
    for i, (d, theme, detail) in enumerate(PHASES, start=1):
        md += '| %d - P%d | %s | %s | %s |\n' % (i, i, d, theme, detail)
    return md

WEEKLY_TARGETS = [
 ('Day 1-7', 'Prelims: all 4 sections base completed; Mains blocks 1-6 (Group A track) or equivalent first blocks of your group', 'At least 300 practice MCQs + sectional Set A', 'Sectional Set A: 60%+ (build-up phase)', 'One-liners: polity, history, geography, economy, science, ecology'),
 ('Day 8-14', 'Prelims syllabus completed once; Mains blocks 7-13; historical 2016 Part I attempted and tagged', 'At least 300 practice MCQs + sectional Set B + 85 historical Q', 'Sectional Set B: 65%+', 'All four formula/rule sheets + one-liners Day 1-12'),
 ('Day 15-21', 'Mains block coverage completed once; two full-length Prelims mocks analysed; Mains sectional set attempted', '100 + 100 mock Q + at least 250 practice Q + Mains set', 'Mock 1: 70%+; Mock 2: 75%+', 'Error log thinned: only unresolved mistakes remain'),
 ('Day 22-26', 'Four Mains revision passes; all Mock 1-2 mistakes re-attempted; timed simulation', 'At least 250 practice Q + one timed Mains set', 'Sectional/full re-test: 80%+', 'One-page must-recall list; error log final'),
 ('Day 27-30', 'Only rapid revision; one full-length simulation; logistics ready', 'One full-length Prelims simulation + light Q', 'Last simulation: 85-90%+ (stretch target 90%+)', 'Everything packed for exam day'),
]

def weekly_table():
    md = '| Phase | Syllabus coverage | Practice volume | Mock / sectional target (own score) | Revision milestone |\n|---|---|---|---|---|\n'
    for a, b, c, d, e in WEEKLY_TARGETS:
        md += '| %s | %s | %s | %s | %s |\n' % (a, b, c, d, e)
    return md

# ---------------- main plan
md = '''# 30-Day Study Plan - ICAR-ASRB Centralized Combined Examination 2026 (T-3 and T-4)

> **Provenance:** Original study plan prepared for this repository on ''' + RESEARCH_DATE_LONG + '''. It is based on the official notification dated 11.11.2026 and the official scheme and syllabus OM dated 28.09.2026. It is **not** an official ASRB/ICAR document.
>
> **Target statement:** the plan targets **90%+ performance** (Prelims: 90+ out of 100; Mains: 270+ out of 300) with disciplined execution. **No score, rank or selection is guaranteed.** The qualifying marks fixed by the notification are 30% (UR), 25% (EWS/OBC) and 20% (SC/ST/PwBD) in each paper; merit is based on Mains aggregate only.

## 1. What the plan covers
- **Common Preliminary (Paper-I):** General Knowledge 25 + General English 25 + Quantitative Aptitude 25 + General Agriculture 25 = 100 questions, 60 minutes, +1 / -0.25. Common for T-3 and T-4.
- **T-3 Mains (Paper-II):** 100 questions x 3 marks = 300 marks, 120 minutes, -1 per wrong answer, **one** functional group chosen from A-J. The daily table uses the **Group A (Agriculture) block order as the default track**; candidates of other groups substitute the equivalent blocks from `T3_Preparation/T3_30_Day_Plan_Technical_Track.pdf`.
- **T-4 Mains (Paper-II):** same paper pattern; **only groups A, B, C, D and J** have T-4 vacancies. See `T4_Preparation/T4_30_Day_Plan_Technical_Track.pdf`.
- **Functional group not yet selected?** Follow the common Prelims columns and the Group A default track only as a placeholder; the group-specific Mains column is explicitly **adaptable / pending your selection** - pick your group's row in the T-3 or T-4 track and replace the Mains focus before Day 8.

## 2. Five phases
''' + phase_table() + '''
## 3. Daily time allocation

### Full-time variant (about 9 hours of focused study)
| Slot | Time | Activity |
|---|---|---|
| 1 | 1.5 h | Prelims subject 1: read notes/one-liners, make 10-15 flash cards |
| 2 | 1.5 h | Prelims subject 2: read notes + solve 25 MCQs (timed) |
| 3 | 2.0 h | Mains functional group: read one topic block + make a one-page sheet + 10-15 MCQs |
| 4 | 1.0 h | Practice: second set of 25 MCQs / re-do wrong questions |
| 5 | 1.0 h | Revision: yesterday's sheets + one-liners (active recall, not re-reading) |
| 6 | 1.0 h | Mock or sectional test on scheduled days; otherwise error-log work |
| Buffer | 1.0 h | Current affairs (20 min), exercise/breaks (20 min), planning next day (20 min) |

### Working variant (about 6 hours)
- Compress slots 1 and 2 to 1 h each, slot 3 to 1.5 h, slot 4 to 1 h, slot 5 to 0.5 h, slot 6 to 1 h (mock days: replace slots 4-6 with the mock and analysis).
- Use commute time for one-liners/audio revision and weekends for the full-length mocks and the extra Mains block reading.

## 4. Day-by-day timetable (30 days)
''' + day_table() + '''
**Reading the table:** "Block n" refers to the numbered topic blocks of the Group A notes in `08_STUDY_MATERIAL/T3_Technical/Group_A_Agriculture_Technical_Notes.pdf` (or `T4_Technical/`). For groups B-J use the block sequence in your group's notes file and the track table in the T-3/T-4 preparation document. The number of MCQs shown is a minimum; quality of review matters more than volume.

## 5. Weekly performance targets (own measurement, not official)
''' + weekly_table() + '''
**How to calculate your mock score:** Prelims = Correct - 0.25 x Wrong (for example 80 correct, 12 wrong, 8 unattempted = 80 - 3 = 77/100). Mains sectional = 3 x Correct - 1 x Wrong. Record every attempt in `11_TRACKERS_AND_DASHBOARD/Mock_Test_Tracker.xlsx`.

## 6. Rules that make the plan work
1. **Active recall over re-reading:** close the notes and write what you remember; check; correct in the error log.
2. **Every mistake enters the error log** with cause and one-line correction; revisit on D+1, D+7 and D+21.
3. **No new topic after Day 27.** Days 27-30 are for consolidation, simulation and logistics.
4. **Mock discipline:** same time of day, no pauses, no notes; analyse for at least as long as the test itself.
5. **Negative marking:** in Prelims attempt only when you can eliminate at least one option with confidence; in Mains skip blind guesses (-1 on 3-mark questions is costly).
6. **Sleep, food and exercise are part of the plan;** a 9-hour study day with 7 hours of sleep beats a 13-hour day with 5 hours of sleep.
7. **If you fall behind:** never skip the revision slot or the mock analysis; cut new-topic reading instead and carry the unfinished block to the next day's buffer.

## 7. Files in this folder
| Folder | File | What it is for |
|---|---|---|
| root | `30_Day_Study_Plan_Complete.pdf` | This master plan |
| Daily_Timetable | `30_Day_Daily_Timetable.pdf` | Day-wise table only (print and tick) |
| Daily_Timetable | `Daily_Completion_Checklist_Template.pdf` | Printable daily checklist |
| T3_Preparation | `T3_30_Day_Plan_Technical_Track.pdf` | Group-wise Mains track for all ten T-3 groups A-J |
| T4_Preparation | `T4_30_Day_Plan_Technical_Track.pdf` | Group-wise Mains track for T-4 groups A, B, C, D, J |
| Revision_Strategy | `Revision_Cycle_And_Error_Analysis_Plan.pdf` | Spaced-revision cycle and error analysis method |
| Exam_Strategy | `Exam_Day_Strategy_And_Time_Management.pdf` | Per-paper attempt plan, scoring arithmetic, checklists |
'''
R(md, '30_Day_Study_Plan_Complete.md', '30_Day_Study_Plan_Complete.pdf', '30-Day Study Plan - ICAR-ASRB 2026 (T-3 and T-4)')

# ---------------- daily timetable only
md = '''# 30-Day Daily Timetable (printable)

> Original AI-assisted study plan, ''' + RESEARCH_DATE_LONG + '''. Based on the official 2026 pattern and syllabus. 90%+ is a target, not a guarantee. The Mains column uses the Group A (Agriculture) default track; substitute your group's blocks from the T-3/T-4 technical track document if you chose another group.

## Phases
''' + phase_table() + '''
## Daily slots
- Full-time (9 h): 1.5 h Prelims subject 1 | 1.5 h Prelims subject 2 + 25 MCQs | 2 h Mains block | 1 h second MCQ set | 1 h revision of yesterday | 1 h mock/error log | 1 h buffer (current affairs, breaks, planning).
- Working (6 h): 1 h + 1 h + 1.5 h + 1 h + 0.5 h + 1 h on the same lines; full mocks on weekend days shown in the table.

## Day-by-day table
''' + day_table() + '''
## Tick boxes
| Day | Studied (tick) | MCQs done | Mock done | Error log updated | Revised yesterday's sheet | Notes |
|---|---|---|---|---|---|---|
'''
for day, _, _, _, _, _ in DAYS:
    md += '| %d |  |  |  |  |  |  |\n' % day
R(md, 'Daily_Timetable/30_Day_Daily_Timetable.md', 'Daily_Timetable/30_Day_Daily_Timetable.pdf', '30-Day Daily Timetable (T-3 and T-4)')

# ---------------- checklist template
md = '''# Daily Completion Checklist (printable template)

> Original AI-assisted template, ''' + RESEARCH_DATE_LONG + '''. Print one page per day or copy the table into your notebook.

## Day ____   Date ____ / ____ / 2026-27   Days to Prelims (tentative February 2027): ____
**Today's plan**
| Slot | Planned subject / topic / block | Target | Done (tick) | Time spent | Actual questions | Correct | Wrong |
|---|---|---|---|---|---|---|---|
| 1 |  | Read + 10 flash cards |  |  |  |  |  |
| 2 |  | Notes + 25 MCQs |  |  |  |  |  |
| 3 | Mains block:  | 1 page sheet + 10 MCQs |  |  |  |  |  |
| 4 |  | 25 MCQs / wrong Qs |  |  |  |  |  |
| 5 | Yesterday's revision | Active recall |  |  |  |  |  |
| 6 | Mock / error log | Test or 10 corrections |  |  |  |  |  |

**End-of-day five questions**
1. Which three facts/formulas did I fail to recall today, and where are they written for revision?
2. What was my accuracy in today's MCQs, and how many marks did negative marking cost?
3. Did I finish the Mains block sheet in my own words?
4. Did I re-attempt yesterday's wrong questions?
5. What is the first thing I will do tomorrow morning?

**Score arithmetic today:** Prelims practice = correct - 0.25 x wrong = ______ ; Mains practice = 3 x correct - 1 x wrong = ______

**Energy and sleep:** sleep ____ h | exercise ____ min | screen breaks ____ | Tomorrow's first slot: ______________________
'''
R(md, 'Daily_Timetable/Daily_Completion_Checklist_Template.md', 'Daily_Timetable/Daily_Completion_Checklist_Template.pdf', 'Daily Completion Checklist (Template)')

# ---------------- T-3 technical track
GROUP_T3 = {
 'A': ('Agriculture (T-3: 699; T-4: 73)', 'Blocks 1-6 in Days 1-7 (ecology; agro-climatic zones/cropping; agroforestry; weed science; soil science; irrigation), Blocks 7-13 in Days 8-14 (farm management; extension; agri engineering; genetics; plant breeding and biotech; plant physiology/biochemistry), Blocks 14-19 in Days 15-21 (pathology; entomology; animal science and dairy; fisheries; horticulture; post-harvest). Days 22-26: four passes across Blocks 1-19; Days 27-30: one-liners, definitions, scientists/institutions, 15-Q practice set.'),
 'B': ('Animal Science (T-3: 115; T-4: 9)', 'Days 1-7: genetics and breeding of livestock, animal nutrition (feeds, TDN/DCP, ration formulation). Days 8-14: animal physiology (digestion, reproduction, lactation) and extension/statistics. Days 15-21: animal health (viral, bacterial, parasitic diseases, vaccines, biosecurity), dairy science (milk composition, processing, products), meat science, poultry and fishery science. Days 22-26: four passes with special attention to species-wise facts (cattle, buffalo, sheep, goat, pig, poultry); Days 27-30: one-liners and the Group B practice set.'),
 'C': ('Fisheries Science (T-3: 90; T-4: 7; provisional eligibility notice dated 18.12.2026 applies)', 'Days 1-7: taxonomy of cultivable fishes, aquaculture systems, pond preparation and water quality. Days 8-14: fish nutrition and feed formulation, breeding and seed production (hypophysation, hatchery), fish physiology and biochemistry. Days 15-21: genetics and biotechnology, fish pathology and health management (EUS, WSSV, argulosis), microbiology, fisheries economics and extension, engineering and post-harvest technology. Days 22-26: four passes; Days 27-30: one-liners, species-scientific-name list and the Group C practice set.'),
 'D': ('Social Science - Home Science/Community Science (T-3: 5; T-4: 2)', 'Days 1-7: foods and nutrition (nutrients, deficiency diseases, balanced diet, food groups). Days 8-14: human development (infancy to old age) and family resource management (time, money, energy, consumer science). Days 15-21: textile and apparel, home science extension and communication, community science (rural development, women empowerment, ICT). Days 22-26: four passes; Days 27-30: one-liners and the Group D practice set (10 Q - add syllabus reading to fill the 100-Q Mains standard).'),
 'E': ('Civil Engineering (T-3 only: 51)', 'Days 1-7: building materials, concrete technology, building construction. Days 8-14: strength of materials, structural analysis and design (RCC, steel). Days 15-21: surveying, soil mechanics and foundations, fluid mechanics and hydraulics, water supply and irrigation structures, environmental engineering, transportation and construction management. Days 22-26: four passes with formula sheets; Days 27-30: one-liners, IS-code basics and the Group E practice set.'),
 'F': ('Agricultural Engineering (T-3 only: 42)', 'Days 1-7: farm power (engines, tractors, PTO) and tillage implements. Days 8-14: sowing, planting, intercultivation, harvesting, threshing and sprayers; equipment design basics. Days 15-21: soil and water conservation engineering, irrigation and drainage, agricultural structures, food processing, renewable energy, instrumentation and precision agriculture. Days 22-26: four passes; Days 27-30: formula sheet and the Group F practice set.'),
 'G': ('Electrical Engineering (T-3 only: 35)', 'Days 1-7: DC circuits, network theorems, AC fundamentals, three-phase systems. Days 8-14: transformers, DC machines, induction and synchronous machines. Days 15-21: power systems, measurement and instrumentation, power electronics, control systems, renewable energy, electrical safety and installation. Days 22-26: four passes with formula sheets; Days 27-30: one-liners and the Group G practice set.'),
 'H': ('Electronics & Instrumentation Engineering (T-3 only: 25)', 'Days 1-7: semiconductor devices, diodes, transistors, amplifiers, op-amps. Days 8-14: digital electronics, logic gates, microprocessors/microcontrollers, communication systems. Days 15-21: sensors and transducers, measurement systems, signal conditioning, control systems, embedded systems, agricultural instrumentation and computing. Days 22-26: four passes; Days 27-30: one-liners and the Group H practice set.'),
 'I': ('Library/Information Science/Documentation Staff (T-3 only: 59)', 'Days 1-7: library and information science foundations, five laws, types of libraries, library management. Days 8-14: classification (DDC, Colon, UDC) and cataloguing (CCC, AACR2, RDA, MARC, OPAC). Days 15-21: information sources and reference services, documentation and information retrieval, ICT and digital libraries, library automation and networking, research methods. Days 22-26: four passes; Days 27-30: one-liners and the Group I practice set.'),
 'J': ('Information Technology (T-3: 133; T-4: 48)', 'Days 1-7: computer fundamentals, number systems, data structures and algorithms. Days 8-14: programming (C/Python/Java basics), operating systems, DBMS and SQL. Days 15-21: computer networks and security, software engineering, web technologies, AI/ML and data science, agricultural informatics and e-governance. Days 22-26: four passes with problem-solving practice; Days 27-30: one-liners and the Group J practice set.'),
}
md = '''# T-3 30-Day Plan - Mains Technical Track (All Functional Groups A-J)

> Original AI-assisted plan, ''' + RESEARCH_DATE_LONG + '''. T-3 has vacancies in **all ten groups A-J** (total 1,254 posts). You may apply for **one** functional group only, and the Mains paper is set from that group's syllabus (100 Q x 3 marks = 300 marks, 120 min, -1 per wrong answer).

## 1. How this track fits the master plan
- **Prelims columns** in `../Daily_Timetable/30_Day_Daily_Timetable.pdf` are common to everyone. Only the "Mains technical focus" column changes with your group.
- **If your group is A (Agriculture):** use the daily table as printed (Blocks 1-19 of the Group A notes).
- **If your group is B-J:** in Days 1-7 replace "Blocks 1-6" with your group's first-phase items below; in Days 8-14 with the second-phase items; in Days 15-21 finish the remaining items and add your group's sectional practice set from `09_PRACTICE_QUESTIONS/T3_Mains_MCQ/`; in Days 22-26 replace "Blocks 1-19" with the four-pass revision of your group's own block list (from `08_STUDY_MATERIAL/T3_Technical/Group_<X>_..._Technical_Notes.pdf`); in Days 27-30 use your group one-liners and practice set.
- **Not yet selected a group?** Follow the Prelims columns and treat the Mains column as **pending group selection**. Do not spend the 2-hour Mains slot on a group you may not choose; instead strengthen Prelims and quantitative/English fundamentals until you decide.

## 2. Group-wise Mains track (phase-wise)
Each paragraph below follows the same phase order as the master plan: **Days 1-7** base; **Days 8-14** major syllabus completion; **Days 15-21** remaining blocks and sectional practice; **Days 22-26** four revision passes; **Days 27-30** one-liners and the practice set.
'''
for g in 'ABCDEFGHIJ':
    name, text = GROUP_T3[g]
    md += '**Group %s - %s.** %s\n\n' % (g, MAINS[g]['name'], text)
md += '''## 3. Weekly targets (Mains component)
| Phase | Target |
|---|---|
| Days 1-7 | First 5-6 blocks read once; one-page sheet per block; 10-15 practice questions attempted |
| Days 8-14 | Next 5-7 blocks read once; group sectional practice set attempted (untimed first, then timed) |
| Days 15-21 | All blocks of the group read at least once; 2 timed sectional attempts; weak blocks listed |
| Days 22-26 | Four revision passes covering every block; one-liners recited; timed sectional re-attempt |
| Days 27-30 | Only one-liners, definitions, formula/scientist lists and the practice set; no new topic |

## 4. T-3 specific reminders
- T-3 Prelims and Mains are the **same paper** as T-4 for the same group; the difference is the post, pay level (T-3 Level 5) and vacancies.
- Groups E, F, G, H and I have **no T-4 vacancies** - a T-4-only applicant cannot choose them; a T-3 applicant can.
- The Group A notes file is the largest; if you chose Group A, start Block 1 on Day 1 and do not fall behind, because Days 15-21 add Blocks 14-19.
- Use `11_TRACKERS_AND_DASHBOARD/Syllabus_Completion.xlsx` (T-3 sheet) to tick every official unit for your group.
'''
R(md, 'T3_Preparation/T3_30_Day_Plan_Technical_Track.md', 'T3_Preparation/T3_30_Day_Plan_Technical_Track.pdf', 'T-3 30-Day Plan - Mains Technical Track (Groups A-J)')

# ---------------- T-4 technical track
GROUP_T4 = {
 'A': ('VAC 73 (UR 49, OBC 9, SC 9, ST 2, EWS 4). The largest T-4 group. Use the daily table as printed (Group A Blocks 1-19).'),
 'B': ('VAC 9 (UR 3, OBC 3, SC 2, ST 0, EWS 1). Days 1-7: breeding, nutrition; Days 8-14: physiology, reproduction, extension; Days 15-21: health, dairy, meat, poultry, fishery; Days 22-26: four passes; Days 27-30: one-liners and Group B set.'),
 'C': ('VAC 7 (UR 6, OBC 1). Days 1-7: taxonomy, aquaculture systems, water quality; Days 8-14: nutrition, breeding, physiology; Days 15-21: genetics/biotech, pathology, economics, extension, engineering, post-harvest; Days 22-26: four passes; Days 27-30: one-liners and Group C set. Eligibility: see the 18.12.2026 notice for provisionally permitted degrees.'),
 'D': ('VAC 2 (UR 2). Days 1-7: foods and nutrition; Days 8-14: human development, family resource management; Days 15-21: textiles, extension, community science; Days 22-26: four passes; Days 27-30: one-liners and Group D set. Only 2 posts - prepare to a high standard.'),
 'J': ('VAC 48 (UR 24, OBC 12, SC 3, ST 4, EWS 5). Days 1-7: fundamentals, data structures, algorithms; Days 8-14: programming, OS, DBMS/SQL; Days 15-21: networks and security, software engineering, web, AI/ML, agricultural informatics; Days 22-26: four passes with problem solving; Days 27-30: one-liners and Group J set.'),
}
md = '''# T-4 30-Day Plan - Mains Technical Track (Groups A, B, C, D and J only)

> Original AI-assisted plan, ''' + RESEARCH_DATE_LONG + '''. T-4 (Senior Technical Assistant, KVKs of ICAR) has **139 vacancies in five functional groups only: A (73), B (9), C (7), D (2) and J (48)**. Groups E, F, G, H and I are T-3 only. Pay Level 6.

## 1. How this track fits the master plan
- The **Prelims preparation is identical** to T-3 (common Paper-I). Use the Prelims columns of `../Daily_Timetable/30_Day_Daily_Timetable.pdf` unchanged.
- The **Mains paper is the same syllabus** as T-3 for groups A, B, C, D and J, but merit and selection are separate for T-4. Only five groups are relevant; ignore Groups E-I.
- **Group A default:** if you chose Group A, the daily table's Mains column applies as printed. For B, C, D or J, replace the Mains column with the phase plan of your group below.
- **Group not yet selected?** The Mains column is **pending selection**; keep the slot for Prelims + fundamentals until you choose.

## 2. Group-wise Mains track
| Group | T-4 vacancies and track | Days 1-7 | Days 8-14 | Days 15-21 | Days 22-30 |
|---|---|---|---|---|---|
| A - Agriculture | 73 | Blocks 1-6 | Blocks 7-13 | Blocks 14-19 + practice set | 4 passes + one-liners |
| B - Animal Science | 9 | Genetics, breeding, nutrition | Physiology, reproduction, extension/statistics | Health, dairy, meat, poultry, fishery | 4 passes + one-liners + set |
| C - Fisheries Science | 7 | Taxonomy, aquaculture, water quality | Nutrition, breeding, physiology/biochemistry | Genetics/biotech, pathology, economics, extension, engineering, post-harvest | 4 passes + one-liners + set |
| D - Social Science / Home Science | 2 | Foods and nutrition | Human development, resource management | Textiles, extension, community science | 4 passes + one-liners + set |
| J - Information Technology | 48 | Fundamentals, data structures, algorithms | Programming, OS, DBMS/SQL | Networks/security, software engineering, web, AI/ML, agri-informatics | 4 passes + problem solving + set |

## 3. Group details
'''
for g in ['A', 'B', 'C', 'D', 'J']:
    md += '**Group %s - %s (T-4 vacancies %d).** %s\n\n' % (g, MAINS[g]['name'], MAINS[g]['t4'], GROUP_T4[g])
md += '''## 4. T-4 specific reminders
- T-4 applicants compete for only 139 posts (48 of them in IT). Choose your group with the vacancy table and your degree eligibility in mind (see the notification and the 18.12.2026 Fisheries eligibility notice).
- The 2026 Mains is the only merit-determining paper; Prelims is qualifying only (UR 30%, EWS/OBC 25%, SC/ST/PwBD 20%). Do not neglect Prelims, but do not over-invest at the cost of the Mains group syllabus.
- T-4 has **no historical question paper** in this repository; every T-4 practice question here is original AI-generated practice. Do not believe claims of "T-4 previous year papers" without verifiable official sources.
- Use `11_TRACKERS_AND_DASHBOARD/Syllabus_Completion.xlsx` (T-4 sheet) for your group's official units.
'''
R(md, 'T4_Preparation/T4_30_Day_Plan_Technical_Track.md', 'T4_Preparation/T4_30_Day_Plan_Technical_Track.pdf', 'T-4 30-Day Plan - Mains Technical Track (Groups A, B, C, D, J)')

# ---------------- revision strategy
md = '''# Revision Cycle and Error Analysis Plan

> Original AI-assisted plan, ''' + RESEARCH_DATE_LONG + '''. Not an official document.

## 1. Spaced revision cycle (for every new topic block)
| Revision | When | What to do | Time |
|---|---|---|---|
| R0 | Same day (slot 3/5) | Close the notes and write a one-page sheet from memory; check gaps | 15-20 min |
| R1 | Next day (D+1) | Active recall of the one-page sheet + 10 quick questions | 10 min |
| R2 | Day 3 | Re-do the questions you got wrong + recite formulas/one-liners | 15 min |
| R3 | Day 7 | Sectional questions from that subject/topic; update error log | 20 min |
| R4 | Day 15 | Rapid one-liner recall; only weak items go on the must-recall list | 10 min |
| R5 | Day 25-28 | Final pass of the must-recall list and error log | 10 min |

**Rule:** a topic is "revised" only when you can reproduce its key facts or formulas **without looking**. Re-reading is not revision.

## 2. Error-log method
1. Every wrong or guessed-right question goes into `08_STUDY_MATERIAL/Revision_Notes/Error_Log_And_Revision_Register_Template.pdf` (or the Weak Topics sheet in the tracker).
2. Tag the cause: concept gap / misread / silly calculation / guess / time pressure / fact not revised.
3. Write a one-line correction in your own words and a re-test date (D+1, D+7).
4. Re-test with a **fresh** question on the same concept, not by memorising the old option.
5. A topic leaves the weak list after two consecutive correct fresh attempts.

## 3. Error-reduction arithmetic
- Prelims: each blind guess has expected value 0.25 x 1 - 0.75 x 0.25 = +0.0625 marks **only if** all options are equally likely; one wrong answer costs 0.25 and one correct earns 1. Attempt when you can eliminate at least one option, skip pure guesses. Check your own mock data: if accuracy on guessed questions is below 25%, stop guessing.
- Mains: each wrong answer costs 1 mark on a 3-mark question; blind guessing three wrong answers costs as much as one correct answer earns. Attempt only when reasonably sure or when you can eliminate two options.
- Target 90%+ means: in Prelims about 90+ correct with very few wrong (for example 92 correct, 4 wrong, 4 skipped = 91/100); in Mains about 92+ correct with at most a few wrong (for example 93 correct, 4 wrong, 3 skipped = 275/300). These are stretch targets for practice, not guarantees.

## 4. Weekly review (every 7th day, 30 minutes)
- Update `11_TRACKERS_AND_DASHBOARD/Study_Tracker.xlsx`: hours, MCQs, accuracy, mock scores, next revision dates.
- Count errors per subject and per cause; pick the single largest cause for next week's focus.
- Check syllabus coverage against `Syllabus_Completion.xlsx`; re-plan the next week using the buffer slots.
- Remove topics from the weak list only if re-tested successfully.

## 5. Mock analysis protocol (90 minutes per full mock)
1. Score with the official formula; record correct, wrong, unattempted, accuracy on attempted.
2. Classify every wrong answer by cause and topic; list 5-8 weak topics.
3. Re-solve the wrong questions without looking at the key; then read the explanations.
4. Identify 2-3 "avoidable" errors (misread, calculation, option trap) and write a prevention rule.
5. Identify 2-3 questions where you spent more than 2 minutes and decide the skip rule for next time.
6. Schedule the weak topics into the next 3 days' slots.
'''
R(md, 'Revision_Strategy/Revision_Cycle_And_Error_Analysis_Plan.md', 'Revision_Strategy/Revision_Cycle_And_Error_Analysis_Plan.pdf', 'Revision Cycle and Error Analysis Plan')

# ---------------- exam strategy
md = '''# Exam-Day Strategy and Time Management

> Original AI-assisted strategy document, ''' + RESEARCH_DATE_LONG + '''. The pattern and marking rules are taken from the official notification dated 11.11.2026 and syllabus OM dated 28.09.2026. Reporting time, gate closing, shift timings and city intimation are **NOT ANNOUNCED** as on 20 December 2026 - follow the admit card when released.

## 1. Paper-by-paper plan
### Preliminary (Paper-I) - 100 questions, 60 minutes, +1 / -0.25, qualifying only
| Time | Action |
|---|---|
| 0-2 min | Read the on-screen instructions, check the question palette and timer, breathe |
| 2-15 min | General Knowledge (25 Q): answer all you know in the first pass; mark doubtful ones for review |
| 15-28 min | General English (25 Q): vocabulary and grammar first; comprehension in the second pass |
| 28-42 min | Quantitative Aptitude (25 Q): pick direct questions first; skip long calculations and return later |
| 42-54 min | General Agriculture (25 Q): direct recall questions; answer confidently |
| 54-58 min | Second pass over marked questions; apply the elimination rule; no blind guesses |
| 58-60 min | Verify that no question is accidentally left blank on the palette; submit |

**Target pace:** 0.6 minute (36 seconds) per question average. **Score arithmetic:** Score = Correct - 0.25 x Wrong. Qualifying: UR 30%, EWS/OBC 25%, SC/ST/PwBD 20%. Prelims marks count only for tie-breaking; the merit list is based on Mains.

### Mains (Paper-II) - 100 questions, 120 minutes, 3 marks each, -1 per wrong answer
| Time | Action |
|---|---|
| 0-2 min | Instructions and palette check |
| 2-37 min | Pass 1: answer every question you know immediately; mark uncertain ones for review |
| 37-72 min | Pass 2: return to marked questions where you can eliminate options; answer them |
| 72-107 min | Pass 3: remaining questions after elimination; skip pure guesses; double-check calculations |
| 107-118 min | Review flagged questions; change an answer only if you find a clear reason |
| 118-120 min | Palette check: no accidental blanks; submit |

**Score arithmetic:** Score = 3 x Correct - 1 x Wrong (out of 300). The notification says "1/3 marks (i.e. 1 marks)" will be deducted per wrong answer; one-third of 3 marks = 1 mark, which is what this plan uses. If ASRB clarifies the wording, follow the clarification.

## 2. Attempt-decision rules
- **Prelims:** attempt if you know it or can eliminate at least one option with confidence. With 4 options and -0.25, the break-even success rate is 25% (0.25 x 1 - 0.75 x 0.25 = +0.0625 at 25%; at 20% it is 0.2 - 0.2 = 0). Three pure guesses in four give expected 0.75 - 0.75 = 0; one in four gives 1 - 0.75 = +0.25. Blind guessing is a variance game - avoid it when you are scoring well.
- **Mains:** with -1 on a 3-mark question the break-even is also 25% (0.25 x 3 - 0.75 x 1 = 0), but the swing per question is 4 marks (3 gained versus 1 lost). Skip blind guesses and invest time in the questions you can solve with certainty.
- **Never** leave a question you are sure of unanswered; **never** spend more than 2 minutes on a single Prelims question in the first pass.

## 3. Exam-day checklist (from the notification; admit card not yet released)
| Item | Status |
|---|---|
| Admission Certificate (admit card) - download from asrb.gov.in only, about one week before the exam | NOT RELEASED yet (as on 20.12.2026) |
| Original photo identity card uploaded in the application (Aadhaar / Voter ID / PAN / Passport / Driving Licence / other State or Central Government photo ID) | Required |
| Two passport-size coloured photographs | Required |
| Smart phones, pagers, smart devices, any communication device or electronic gadget | Prohibited on centre premises |
| PwBD scribe request (if applicable) at least 10 days before the exam to t3t42026@asrb.gov.in | Apply in time; compensatory time 20 minutes per hour |
| Reporting time, gate closing time, shift, city/centre, biometric procedure | NOT ANNOUNCED as on 20.12.2026 - read the admit card and check asrb.gov.in |
| Contact for queries | 011-25846166 / 25848172 (Extn. 314), 09:30-17:00 Mon-Fri; t3t42026@asrb.gov.in |

## 4. The night before and the morning of the exam
- Keep the admit card, original ID, photographs and simple stationery ready in one folder; check the centre location and travel time (city intimation not yet announced).
- No new topic after Day 27; read only one-liners, the formula sheet and current affairs.
- Sleep 7-8 hours. Eat a normal meal. Reach the centre before the reporting time printed on the admit card (not announced yet - do not rely on any unconfirmed time).
- Follow all instructions of the invigilators; any unfair means can lead to disqualification and debarment.

## 5. After the exam
- ASRB will place tentative answer keys on asrb.gov.in; objections cost Rs. 50 per question and are online only. Compare your responses, but remember there is no re-evaluation.
- Save the official papers, keys and notices in this repository structure and update `12_SOURCE_REGISTER/`.
'''
R(md, 'Exam_Strategy/Exam_Day_Strategy_And_Time_Management.md', 'Exam_Strategy/Exam_Day_Strategy_And_Time_Management.pdf', 'Exam-Day Strategy and Time Management')

W('README.md', '''# 30-Day Study Plan (10)

An original, AI-assisted study plan built on the official 2026 pattern and syllabus. Start on any date; the "Day" numbers are relative. Pre-requisite: read `04_EXAM_PATTERN_AND_MARKING/` and `02_EXAM_DATES_AND_TIMINGS/ASRB_2026_Schedule_Status_T3_T4_2026-12-20.pdf` first.

| File | Content |
|---|---|
| `30_Day_Study_Plan_Complete.pdf` | Master plan: phases, daily time allocation, day-by-day timetable, weekly targets, rules |
| `Daily_Timetable/30_Day_Daily_Timetable.pdf` | Printable day-wise table with tick boxes |
| `Daily_Timetable/Daily_Completion_Checklist_Template.pdf` | Printable daily checklist |
| `T3_Preparation/T3_30_Day_Plan_Technical_Track.pdf` | Group-wise Mains track for T-3 groups A-J |
| `T4_Preparation/T4_30_Day_Plan_Technical_Track.pdf` | Group-wise Mains track for T-4 groups A, B, C, D, J |
| `Revision_Strategy/Revision_Cycle_And_Error_Analysis_Plan.pdf` | Spaced revision (D+1, D+3, D+7, D+15), error log method, mock analysis protocol |
| `Exam_Strategy/Exam_Day_Strategy_And_Time_Management.pdf` | Per-paper time plan, scoring arithmetic, attempt rules, exam-day checklist |

**Target:** 90%+ performance in practice (Prelims 90+/100; Mains 270+/300). This is an aspirational target - no score or selection is guaranteed. **No new topic after Day 27.**
''')

print('plan generated; days', len(DAYS))
