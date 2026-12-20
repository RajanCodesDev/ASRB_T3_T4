# -*- coding: utf-8 -*-
"""PYQ folders documentation and evidence-based 2016 analysis."""
import os, sys, csv, json, io
from collections import Counter, OrderedDict
sys.path.insert(0, os.path.dirname(__file__))
from docgen import render_md
from data_official import REPO, RESEARCH_DATE_LONG
from data_pyq import OFFICIAL_2016, SECTION_LABEL, SECTION_SHORT, AGRIDOTS_SECTIONS

BASE = os.path.join(REPO, '07_PYQ_ANALYSIS')
SUB = 'Historical 2016 T-3 evidence only | Prepared ' + RESEARCH_DATE_LONG + ' | Not an official ASRB publication | No 2026 PYQ exists yet'

def W(rel, text, base=REPO):
    p = os.path.join(base, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(text)

def R(md, rel_md, rel_pdf, title, base=BASE):
    render_md(md, os.path.join(base, rel_pdf), os.path.join(base, rel_md), title=title, subtitle=SUB)

# ------------------------------------------------------------------ 05 READMEs
P05 = '05_PREVIOUS_YEAR_QUESTION_PAPERS'
W(P05 + '/README.md', '''# Previous-Year Question Papers (05)

**Status as on 20 December 2026: there are NO previous-year question papers for the 2026 scheme.** The first Centralized Combined Examination-2026 (T-3 and T-4, two-stage CBT, groups A-J) has not yet been held (Prelims is tentatively February 2027), so no 2026 prelims/mains paper, shift-wise paper, challenge document or official key can exist yet. Nothing here is labelled as a 2026 PYQ.

## What is actually available (all HISTORICAL REFERENCE, 2016, old scheme)

| File | Classification | Post | Year | What it is | Official? |
|---|---|---|---|---|---|
| `Combined_Examinations/T3_2016_Paper_Reconstruction_With_Key_AgriDots_ThirdParty.pdf` | **D - third-party reconstruction** | T-3 | 2016 | 18-page clean English PDF, 130 questions (GK 20, English 20, QA 20, General Agriculture 40, Library Science 15, Engineering/Workshop 15) with answers and explanations written by AgriDots | **NO.** Not an official paper; a different question set from the scanned official booklet; explanations mention post-2016 events. |
| `Combined_Examinations/T3_2016_CCIITA_Question_Paper_Scan_UnofficialHost.pdf` | **A-equivalent (scan of official booklet, unofficial host)** | T-3 | 2016 | 18-page scan of the bilingual (Hindi + English) ASRB CCIITA-2016 booklet: Part I Q1-85 (GK 20, English 20, Mathematics 20, Agriculture 25) + Part II Q86-100 for Code 01 Agriculture, Code 02 Library Science, Code 03 Engineering/Workshop and Code 04 Hindi | Original booklet by ASRB, but the scan was obtained from helpBIOTECH (Google Drive), **not** an ASRB/ICAR domain: verification = unverified unofficial host. |
| `Related_ICAR_Examinations/ASRB_2016_Notice_T3_Common_Written_Exam_2016-06-02.pdf` | Official historical notice | T-3 | 2016 | ASRB notice F.No. 9(1)/2016-Exam-I dated 02.06.2016: common written examination 17.07.2016 (Sunday) 10:00-12:00 for T-3 in 52 ICAR institutes | Yes (ASRB notice; copy hosted on ICAR-CRIDA) |

## Critical warning on the 2016 scheme
The 2016 examination was a **single 2-hour written paper** (no two-stage CBT, no preliminary qualifying stage, no groups A-J, different functional codes 01-04). It is **not** a model of the 2026 pattern, marking (2026 Prelims has -0.25; Mains has -1 per wrong answer on 3-mark questions) or syllabus. Use it only for subject familiarity and practice.

## Two 2016 artifacts, two different question sets
The scanned official booklet (English version) Q1 asks "The largest producer of iron ore in India is ..." and Q2 asks "Who is the author of the book 'My Experiments with Truth'?". The AgriDots reconstruction Q1 asks "Who was the first Indian to score a triple century in Test cricket?" and Q2 "During a period of inflation, a central bank should generally ...". The official Part-I key (Q1 = A, Q2 = C, Q3 = A ...) also does not match AgriDots' key (Q1 = A, Q2 = B, Q3 = D ...). They are therefore **different question sets**. The AgriDots paper cannot be verified against the official booklet and is used only as a secondary, clearly separated third-party source. See `07_PYQ_ANALYSIS/00_PYQ_Analysis_Overview.pdf`.

## Why the other folders are empty
`T3/Preliminary`, `T3/Mains`, `T3/Year_Wise`, `T4/Preliminary`, `T4/Mains`, `T4/Year_Wise`: no authentic paper is available for these slots (see each folder's `README.md`). `T4` papers: **no authentic T-4 question paper of any year was found**; nothing is placed there under a T-4 label.
''')

T3_README = '''# {slot} - T-3 {slot2}

**Status as on 20 December 2026: no paper available for this slot.**

- The 2026 T-3 Preliminary and Mains CBT have not yet been held (Prelims tentatively February 2027); no 2026 paper exists.
- Before 2026, ASRB T-3 recruitment was conducted institute-wise by a single written paper under the old scheme (see the 2016 material under `05_PREVIOUS_YEAR_QUESTION_PAPERS/Combined_Examinations/`), not as a separate Preliminary/Mains CBT. Hence there is no genuine "T-3 Prelims PYQ" or "T-3 Mains PYQ" from any earlier year.
- The only authentic historical T-3 paper collected is the **2016 single-paper** CCIITA booklet, kept in `../Combined_Examinations/` rather than mislabelled here.

If ASRB publishes 2026 papers, memory-based papers or official keys after the examination, save them here with the actual year (for example `T3_Prelims_PYQ_2027.pdf` or as applicable) and record them in `12_SOURCE_REGISTER/Download_Register.xlsx`.
'''
for slot, slot2 in (('Preliminary', 'Preliminary (Paper-I)'), ('Mains', 'Mains (Paper-II)'), ('Year_Wise', 'Year-wise papers')):
    W('%s/T3/%s/README.md' % (P05, slot), T3_README.format(slot=slot, slot2=slot2))

T4_README = '''# {slot} - T-4 {slot2}

**Status as on 20 December 2026: no T-4 question paper of any year is available.**

- The 2026 T-4 Preliminary and Mains CBT have not yet been held; no 2026 paper exists.
- No authentic earlier T-4 (Senior Technical Assistant, KVKs) question paper, answer key or official sample paper was located on ASRB/ICAR sources during this research.
- In line with the brief ("If an exact T-4 paper is unavailable, explicitly report this and collect only clearly labelled relevant alternatives"), nothing is labelled as a T-4 PYQ. The 2016 T-3 single-paper booklet in `../Combined_Examinations/` is a related, clearly labelled historical alternative only; the T-4 Mains syllabus is common to T-3 for the five T-4 groups (A, B, C, D, J) under the 2026 scheme.

Record this gap in `12_SOURCE_REGISTER/Missing_Documents.xlsx` when reviewing the repository.
'''
for slot, slot2 in (('Preliminary', 'Preliminary (Paper-I)'), ('Mains', 'Mains (Paper-II)'), ('Year_Wise', 'Year-wise papers')):
    W('%s/T4/%s/README.md' % (P05, slot), T4_README.format(slot=slot, slot2=slot2))

W(P05 + '/Combined_Examinations/README.md', '''# Combined Examinations (Historical 2016 material)

| File | Year | Post | Group / paper | Classification | Publisher / original URL | Answer key | Verification |
|---|---|---|---|---|---|---|---|
| `T3_2016_CCIITA_Question_Paper_Scan_UnofficialHost.pdf` | 2016 (exam 17.07.2016) | T-3 | Single paper: Part I Q1-85 (GK 20, English 20, Mathematics 20, Agriculture 25) + Part II Q86-100 for Code 01 Agriculture / Code 02 Library Science / Code 03 Engineering & Workshop / Code 04 Hindi | A-equivalent: scan of the official ASRB booklet, hosted unofficially | Original examiner ASRB; scan hosted by helpBIOTECH (Google Drive; see SRC-10 in Download_Register.xlsx) | Part I Q1-85 answer key scan is in `06_OFFICIAL_ANSWER_KEYS/T3/`; Part II key not present in the collected extract | Unverified unofficial host; visual read confirms ASRB booklet format, bilingual Hindi + English |
| `T3_2016_Paper_Reconstruction_With_Key_AgriDots_ThirdParty.pdf` | 2016 (labelled) | T-3 | 130 Q: GK 20, English 20, QA 20, General Agriculture 40, Library Science 15, Engineering/Workshop 15 | **D - third-party reconstruction / practice paper** | AgriDots; https://agridots.com/courses/exam-icar-ta-t3-t4/pdf/icar-ta-t3-2016-previous-year-question-paper.pdf | Own answer key and explanations (not official) | Unverified third party; question set differs from the official scan; not an official PYQ |
''')

W(P05 + '/Related_ICAR_Examinations/README.md', '''# Related ICAR Examinations

`ASRB_2016_Notice_T3_Common_Written_Exam_2016-06-02.pdf` - ASRB notice F.No. 9(1)/2016-Exam-I dated 02.06.2016 for the Common Written Examination for Technical Assistant (T-3) held on 17.07.2016 (Sunday), 10:00 AM to 12:00 noon, in 52 ICAR Research Institutes (copy hosted on icar-crida.res.in, downloaded with certificate verification disabled because the host TLS certificate had expired).

HISTORICAL REFERENCE ONLY. It shows the old single-paper scheme and must not be used as evidence for 2026 dates, timings or pattern.
''')

# ------------------------------------------------------------------ 06 READMEs
P06 = '06_OFFICIAL_ANSWER_KEYS'
W(P06 + '/README.md', '''# Official Answer Keys (06)

**No 2026 answer key exists yet** (the examination has not been held). The only key in this repository is a HISTORICAL 2016 scan.

| File | Year | Post | Coverage | Classification | Verification |
|---|---|---|---|---|---|
| `T3/ASRB_Official_Answer_Key_2016_T3_PartI_Scan_UnofficialHost.pdf` | 2016 | T-3 | Part I, Q1-85 only (signed; dated 02.08.2016; Q10 marked "B+D") | **B-equivalent** - scan of the signed official ASRB key, hosted unofficially (helpBIOTECH Google Drive) | Unverified unofficial host; key carries ASRB signature and watermark; figure matches the official Part-I key in the scanned booklet |

Notes:
- The key covers the **Part I** questions of the 2016 booklet scan in `05_PREVIOUS_YEAR_QUESTION_PAPERS/Combined_Examinations/`. It does **not** match the AgriDots third-party reconstruction, which is a different question set.
- Part II (optional group Code 01/02/03/04) keys were not part of the collected 2-page extract.
- After the 2026 exams ASRB will publish tentative keys on asrb.gov.in (objections Rs. 50 per question, online only); save them in `T4/` or `Combined_Examinations/` with the actual year and update the registers.
''')
W(P06 + '/T3/README.md', 'Contains the historical 2016 T-3 Part-I answer key scan (Q1-85). No 2026 T-3 key exists yet.\n')
W(P06 + '/T4/README.md', 'No T-4 answer key of any year was located, and the 2026 T-4 examination has not been held. Empty by design; see ../README.md.\n')
W(P06 + '/Combined_Examinations/README.md', 'Reserved for 2026 Preliminary (Paper-I) keys, which are common to T-3 and T-4 and will be published by ASRB after the examination. None exists as on 20 December 2026.\n')

# ------------------------------------------------------------------ analysis computations
sec_counts = Counter(q['section'] for q in OFFICIAL_2016)
area_counts = Counter((q['section'], q['area']) for q in OFFICIAL_2016)
topic_map = OrderedDict()
for q in OFFICIAL_2016:
    k = (q['section'], q['area'], q['topic'])
    topic_map.setdefault(k, []).append(q['n'])
# order topics by count desc then first appearance
topic_rank = sorted(topic_map.items(), key=lambda kv: (-len(kv[1]), kv[1][0]))
area_rank = sorted(area_counts.items(), key=lambda kv: (-kv[1], min(q['n'] for q in OFFICIAL_2016 if (q['section'], q['area']) == kv[0])))
print('sections', sec_counts, 'areas', len(area_rank), 'topics', len(topic_rank))

# CSV evidence map
rows = [['Question_No', 'Section', 'Area', 'Topic', 'Stem_Summary', 'Official_Key_Part_I_only', 'Source']]
for q in OFFICIAL_2016:
    rows.append([q['n'], SECTION_SHORT[q['section']], q['area'], q['topic'], q['stem'], q['key'] if q['key'] != '-' else 'Not in collected key extract', 'Official 2016 booklet scan (English version), unofficial host'])
with io.open(os.path.join(BASE, 'Historical_2016_Official_Scan_Question_Map.csv'), 'w', encoding='utf-8-sig', newline='') as f:
    csv.writer(f).writerows(rows)

# ---- overview document
md = '''# PYQ Analysis - Overview, Evidence Base and Method

> **Bottom line:** No 2026 PYQ exists. The only usable historical evidence is the 2016 T-3 single paper (old scheme). Everything below is **HISTORICAL REFERENCE** and describes **one** paper; it cannot establish "frequently asked" topics for the 2026 CBT and is not a substitute for the official syllabus.

## 1. What was analysed

| # | Artifact | Questions | Key | Use in this analysis |
|---|---|---|---|---|
| E1 | **Scanned official 2016 booklet (English version)** - `05_PREVIOUS_YEAR_QUESTION_PAPERS/Combined_Examinations/T3_2016_CCIITA_Question_Paper_Scan_UnofficialHost.pdf` | Part I Q1-85 + Part II Code 01 Agriculture Q86-100 = **100** (also contains Code 02 Library Science and Code 03 Engineering/Workshop Q86-100, not analysed here) | Official signed key for Q1-85 only (Q10 = B+D); Part II key not in the collected extract | **Primary evidence.** Each of the 100 questions was read from the scan and tagged with area and topic (see `Historical_2016_Official_Scan_Question_Map.csv`) |
| E2 | **AgriDots third-party reconstruction** - `.../T3_2016_Paper_Reconstruction_With_Key_AgriDots_ThirdParty.pdf` | 130 (GK 20, English 20, QA 20, General Agriculture 40, Library Science 15, Engineering/Workshop 15) | Its own key and explanations | **Secondary only.** Used for section-structure comparison; excluded from topic-frequency counts |
| E3 | **ASRB notice dated 02.06.2016** - `05_PREVIOUS_YEAR_QUESTION_PAPERS/Related_ICAR_Examinations/ASRB_2016_Notice_T3_Common_Written_Exam_2016-06-02.pdf` | - | - | Establishes exam date 17.07.2016, 10:00-12:00, single paper |

## 2. Why the AgriDots PDF is NOT counted as the 2016 paper
- The first five GK questions of the two documents are completely different (iron-ore state / Gandhi's autobiography / Telangana capital / Children's Day / Deccan Plateau in the scan versus triple century / inflation / Dadasaheb Phalke / Kanchenjunga / RBI Governor in AgriDots).
- Their answer keys differ from question 2 onwards (scan key Q2 = C; AgriDots key Q2 = B).
- AgriDots' explanations refer to events after 2016 ("as of November 2026"), so the PDF is a modern third-party reconstruction/practice set built around a 2016 label.
- It is therefore classification **D** (third-party reconstruction / practice paper), **not** an official PYQ, and is kept out of all frequency counts to avoid mixing two different sets.

## 3. The 2016 paper structure (official scan)
| Part | Section | Questions | Marks (implied at 1 mark each) |
|---|---|---|---|
| Part I (compulsory for all) | Section A - General Knowledge | 20 (Q1-20) | 20 |
| Part I | Section B - General English | 20 (Q21-40) | 20 |
| Part I | Section C - Mathematics | 20 (Q41-60) | 20 |
| Part I | Section D - Agriculture | 25 (Q61-85) | 25 |
| Part II (one optional group) | Code 01 Agriculture | 15 (Q86-100) | 15 |
| Part II | Code 02 Library Science / Code 03 Engineering & Workshop / Code 04 Hindi | 15 each | 15 |

**This is an old single-paper scheme.** It is NOT the 2026 pattern: the 2026 exam is a computer-based two-stage examination (Prelims: 100 Q, 1 hour, -0.25; Mains: 100 Q, 2 hours, 3 marks per question, -1 per wrong answer, group-specific, 10 functional groups A-J). See `04_EXAM_PATTERN_AND_MARKING/`.

## 4. Method and limitations
- **Method:** every question in the English pages of the scanned booklet (Q1-100 including Code 01) was read from page images, given a short stem summary, an area label and a topic label, and linked to the official key where available (Q1-85). Counts are simple tallies of those labels.
- **Single paper:** n = 1 (one 100-question paper). "Frequency" means "number of questions in this one 2016 paper"; a topic with 2 questions is **not** thereby proven to be important in 2026.
- **Scan quality:** the scan is an unofficial-host copy of the bilingual booklet; questions were read visually. Stems here are summaries, not a certified transcription; for the exact wording always use the PDF page.
- **Key gap:** Part II Code 01 key (Q86-100) is not in the collected key extract, so those 15 questions have no verified official answer here.
- **No T-4 paper:** no authentic T-4 paper of any year was found; no T-4 frequency claim is made.
- **Syllabus change:** the 2026 Prelims adds Quantitative Aptitude and General Agriculture explicitly with 25 questions each; the 2016 paper had Mathematics 20 and Agriculture 40 (25 Part I + 15 Part II for Code 01). The 2026 Mains is group-specific (groups A-J) and has no counterpart in the 2016 single paper.

## 5. Files in this folder
| Folder | File | Content |
|---|---|---|
| root | `00_PYQ_Analysis_Overview.pdf` | This document |
| root | `Historical_2016_Official_Scan_Question_Map.csv` | Question-by-question map of the 100 analysed questions with official key (Q1-85) |
| Topic_Frequency | `Subject_Wise_Distribution_2016.pdf` | Section and area distribution |
| Topic_Frequency | `Topic_Wise_Frequency_2016.pdf` | Topic-wise counts (all topics, with question numbers) |
| Repeated_Questions | `Repeated_Concepts_2016.pdf` | Concepts repeated inside the paper and links to the 2026 syllabus |
| Important_Topics | `Top_100_Priority_Topics.pdf` | Evidence-ranked topics plus syllabus-expected topics (clearly separated) |
| Difficulty_Analysis | `Difficulty_And_Pattern_Observations_2016.pdf` | Qualitative difficulty and question-style observations |
'''
R(md, '00_PYQ_Analysis_Overview.md', '00_PYQ_Analysis_Overview.pdf', 'PYQ Analysis - Overview, Evidence Base and Method')

# ---- subject-wise distribution
md = '''# Subject-wise Question Distribution - 2016 Official Scan (Historical Reference)

> **Evidence base:** 100 questions of the 2016 T-3 paper (official scanned booklet, English version, Code 01 Agriculture). **One paper only** - historical, old scheme. Not a prediction for 2026.

## 1. Section-wise distribution
| Section | Questions | Share | Question numbers |
|---|---|---|---|
| General Knowledge | 20 | 20% | Q1-20 |
| General English | 20 | 20% | Q21-40 |
| Mathematics (Quantitative Aptitude) | 20 | 20% | Q41-60 |
| General Agriculture (Part I) | 25 | 25% | Q61-85 |
| Agriculture Code 01 (Part II) | 15 | 15% | Q86-100 |
| **Total** | **100** | **100%** | Q1-100 |

**Technical vs non-technical split (broad):** non-technical = GK + English + Mathematics = 60 questions (60%); agriculture/technical = 40 questions (40%) for a Code 01 candidate. For Code 02 (Library Science) or Code 03 (Engineering/Workshop) candidates the non-technical share is 70% and the technical group share 15% (Part I Agriculture 25 questions still compulsory in 2016). *This split does not carry over to 2026*, where Prelims is 25/25/25/25 and Mains is 100% functional-group subject.

## 2. Area distribution within General Knowledge (20 Q)
| Area | Questions | Q nos. |
|---|---|---|
'''
for (sec, area), c in sorted([(k, v) for k, v in area_rank if k[0] == 'GK'], key=lambda kv: (-kv[1], min(q['n'] for q in OFFICIAL_2016 if (q['section'], q['area']) == kv[0]))):
    qn = ', '.join(str(q['n']) for q in OFFICIAL_2016 if q['section'] == 'GK' and q['area'] == area)
    md += '| %s | %d | %s |\n' % (area, c, qn)
md += '''
**Reading:** Geography (5) and Polity (3) together supplied 8 of 20 GK questions; History, Static GK, Economy and Sports contributed 2 each, and agriculture GK, general science, current affairs and literature 1 each. Current-affairs-type questions were tied to 2016 (RBI Governor, Dadasaheb Phalke Award, NITI Aayog chairperson, Telangana capital), so they cannot be reused as facts for 2026 - only the *pattern* (who holds a post now, which award, which capital) transfers.

## 3. Area distribution within General English (20 Q)
| Area | Questions | Q nos. |
|---|---|---|
'''
for (sec, area), c in sorted([(k, v) for k, v in area_rank if k[0] == 'ENG'], key=lambda kv: (-kv[1], min(q['n'] for q in OFFICIAL_2016 if (q['section'], q['area']) == kv[0]))):
    qn = ', '.join(str(q['n']) for q in OFFICIAL_2016 if q['section'] == 'ENG' and q['area'] == area)
    md += '| %s | %d | %s |\n' % (area, c, qn)
md += '''
**Reading:** grammar (9) and vocabulary (8) dominated, with spelling (2) and one idiom question; there was **no reading comprehension passage** in the 2016 Part I English section. The 2026 official syllabus explicitly lists comprehension, so do not infer "no comprehension" for 2026.

## 4. Area distribution within Mathematics (20 Q)
| Area | Questions | Q nos. |
|---|---|---|
'''
for (sec, area), c in sorted([(k, v) for k, v in area_rank if k[0] == 'MATH'], key=lambda kv: (-kv[1], min(q['n'] for q in OFFICIAL_2016 if (q['section'], q['area']) == kv[0]))):
    qn = ', '.join(str(q['n']) for q in OFFICIAL_2016 if q['section'] == 'MATH' and q['area'] == area)
    md += '| %s | %d | %s |\n' % (area, c, qn)
md += '''
**Reading:** arithmetic for commercial aptitude dominated - profit and loss (4) was the largest area, followed by number system (3), then simplification, percentage, mensuration, time and work, time/speed/distance and interest (2 each) and ratio and proportion (1). No trigonometry, no statistics/data interpretation in this 2016 paper, although both are in the 2026 syllabus.

## 5. Area distribution within Agriculture (Part I 25 Q + Code 01 Part II 15 Q = 40 Q)
| Area | Part I Q | Part II Q | Total | Q nos. |
|---|---|---|---|---|
'''
agri_areas = []
for (sec, area) in sorted(set((q['section'], q['area']) for q in OFFICIAL_2016 if q['section'] in ('AGRI-I', 'AGRI-II')), key=lambda x: x[1]):
    pass
areas_all = []
for q in OFFICIAL_2016:
    if q['section'] in ('AGRI-I', 'AGRI-II') and q['area'] not in areas_all:
        areas_all.append(q['area'])
for area in areas_all:
    q1 = [q['n'] for q in OFFICIAL_2016 if q['section'] == 'AGRI-I' and q['area'] == area]
    q2 = [q['n'] for q in OFFICIAL_2016 if q['section'] == 'AGRI-II' and q['area'] == area]
    qall = q1 + q2
    md += '| %s | %d | %d | %d | %s |\n' % (area, len(q1), len(q2), len(qall), ', '.join(map(str, qall)))
md += '''| **Total** | **25** | **15** | **40** | |

**Reading:** in the 2016 paper, biotechnology (6: five in Part I including the host-bacterium question, plus embryo culture in Part II), plant pathology (4), plant breeding (3), genetics (3), ecology (2), dairy science (2: ice-cream emulsifier and cheese eye formation) and entomology (2) were the recurring technical areas among the 40 agriculture questions; the remaining 18 questions were spread one each over 18 other areas. The 2026 General Agriculture syllabus is far broader (7 blocks) and the Mains paper for Group A is a 100-question paper - this 2016 distribution is only a historical snapshot.

## 6. Comparison with the AgriDots third-party reconstruction (secondary, NOT added to counts)
| Section | Official scan (analysed) | AgriDots reconstruction (not analysed for topics) |
|---|---|---|
| General Knowledge | 20 | 20 |
| General English | 20 | 20 |
| Mathematics / Quantitative Aptitude | 20 | 20 |
| Agriculture | 25 (Part I) + 15 (Part II Code 01) = 40 | 40 (combined) |
| Library Science / Engineering (Part II alternatives) | 15 each (in the scan) | 15 each |
| **Total per candidate** | **100** | **100** |

Both documents share the same section arithmetic (20/20/20/40, or 20/20/20/25 + 15 for non-agriculture groups), but the questions themselves differ. Section-structure agreement across the two independent-looking documents is weak corroboration that the 2016 paper had this layout.
'''
R(md, 'Topic_Frequency/Subject_Wise_Distribution_2016.md', 'Topic_Frequency/Subject_Wise_Distribution_2016.pdf', 'Subject-wise Question Distribution - 2016 Official Scan (Historical Reference)')

# ---- topic-wise frequency
md = '''# Topic-wise Question Frequency - 2016 Official Scan (Historical Reference)

> **Evidence base:** the 100 analysed questions (Part I Q1-85 + Code 01 Q86-100) of the scanned official 2016 booklet. **Count = number of questions on that topic in this one paper.** A count of 2 means the topic appeared twice in 2016; it does **not** prove high frequency in 2026. Topics with no 2016 appearance are not listed here (see `../Important_Topics/Top_100_Priority_Topics.pdf` for syllabus-expected topics).

## How to read the table
- "Topic" is the fine label assigned to the question; "Area" is the broader subject.
- Part II (Q86-100) has no official key in the collected extract - the key column marks these as "-".
- Q10 in the official key is marked **B+D** (both options correct).

## All topics observed in the paper (ranked by count, then by first appearance)
| Rank | Section | Area | Topic | Count | Question numbers |
|---|---|---|---|---|---|
'''
for i, ((sec, area, topic), ns) in enumerate(topic_rank, start=1):
    md += '| %d | %s | %s | %s | %d | %s |\n' % (i, SECTION_SHORT[sec], area, topic, len(ns), ', '.join(map(str, ns)))
md += '''
## Topic frequency by count band (one row per topic)
| Count in the 2016 paper | Section | Topic |
|---|---|---|
'''
bands = OrderedDict()
for (sec, area, topic), ns in topic_rank:
    bands.setdefault(len(ns), []).append((SECTION_SHORT[sec].split(' (')[0], topic))
for c in sorted(bands, reverse=True):
    for sname, topic in bands[c]:
        md += '| %d | %s | %s |\n' % (c, sname, topic)

md += '''
## What this does and does not support
- **Supported:** within this 2016 paper, the most-represented fine topics were profit and loss (4 questions) and biotechnology (6 questions, including the embryo-culture question in Part II); plant pathology (4), plant breeding (3), genetics (3, including the gene-term question repeated in Part I and Part II), number system (3), ecology (2), dairy science (2), entomology (2), time and work (2), time-speed-distance (2), interest (2), percentage (2), mensuration (2), articles (2), active-to-passive voice (2) and fundamental rights (2) followed. Geography appeared in 5 questions but spread over 5 different fine topics (minerals, physiography, states, peaks, boundaries), and vocabulary in 8 questions spread over synonyms, antonyms, one-word substitution, fill-in-the-blank and word meaning.
- **Not supported:** any statement such as "profit and loss is asked every year", "biotechnology has 8% weightage in 2026", or "these topics repeat in T-4 papers". There is only one analysed paper and no T-4 paper at all.
- **Not claimed:** top-200 MCQs "based on past papers". The 200 original practice MCQs in `09_PRACTICE_QUESTIONS/` are AI-original practice, labelled as such, with a syllabus map - not reconstructed PYQs.
'''
R(md, 'Topic_Frequency/Topic_Wise_Frequency_2016.md', 'Topic_Frequency/Topic_Wise_Frequency_2016.pdf', 'Topic-wise Question Frequency - 2016 Official Scan (Historical Reference)')

# ---- repeated concepts
rep = [t for t in topic_rank if len(t[1]) > 1]
md = '''# Repeated Concepts - Inside the 2016 Paper and Across Documents

> **Evidence base:** 100 analysed questions of the scanned official 2016 booklet (Code 01). Only **one** paper exists, so "repeated" can only mean repeated within this paper, or a concept shared with another document. No year-to-year repetition can be computed.

## 1. Concepts repeated inside the 2016 paper (same topic label, 2+ questions)
| Section | Area | Topic | Q nos. | Count | Nature of repetition |
|---|---|---|---|---|---|
'''
for (sec, area, topic), ns in rep:
    md += '| %s | %s | %s | %s | %d | Same concept examined twice with different wording |\n' % (SECTION_SHORT[sec], area, topic, ', '.join(map(str, ns)), len(ns))
md += '''
**Near-duplicate pair:** Q69 (Part I) "Who coined the term gene?" and Q86 (Part II Code 01) "The term gene was coined by" are effectively the same question repeated in the same paper (both point to Johannsen). **Q94 (Part II) "organisms tolerating a narrow range of temperature"** is conceptually identical to AgriDots Q61, and **Q92 boron deficiency / pear cracking**, **Q95 DDT**, **Q96 alleles**, **Q72 wheat rust** are concepts that also appear in the AgriDots set. Because the two documents are different question sets, such overlaps suggest a shared pool of standard textbook facts, not identical questions.

## 2. Concepts from the 2016 paper that are still explicitly in the 2026 official syllabus
| 2016 concept (Q nos.) | 2026 syllabus anchor | Still relevant? |
|---|---|---|
| Fundamental Rights, polity (Q7, Q18) | Prelims GK - Indian polity and constitution | Yes, concept only (facts may change) |
| Geography: minerals, physiography, peaks, boundaries (Q1, Q5, Q6, Q10, Q14) | Prelims GK - Indian geography | Yes |
| Revolutions - Blue Revolution (Q8) | Prelims General Agriculture - agricultural economy/current affairs | Yes |
| Synonym, antonym, one-word, idioms, voice, articles (Q21-40) | Prelims General English - vocabulary, grammar | Yes |
| Profit and loss, percentage, interest, time-work, time-speed-distance, mensuration (Q41-60) | Prelims Quantitative Aptitude - arithmetic and mensuration | Yes |
| PCR, restriction enzymes, gene library, gene therapy, host bacterium (Q61, Q66, Q71, Q76, Q81) | Mains Group A/J and Prelims General Agriculture - biotechnology | Yes |
| Red rot, papaya collar rot, wheat rust, bacterial disease (Q62, Q67, Q72, Q77) | Prelims General Agriculture - plant protection; Mains Group A - plant pathology | Yes |
| Gene, alleles, Johannsen, emasculation (Q69, Q86, Q91, Q96) | Mains Group A - genetics and plant breeding | Yes |
| Law of limiting factor - Blackman (Q82), Rogers diffusion (Q74) | Mains Group A - plant physiology / agricultural extension | Yes |
| Fishes, true fish (Q63, Q68) | Mains Group B/C and Prelims General Agriculture - animal science and fisheries | Yes |
| Oxalates in feed, emulsifiers in ice cream (Q78, Q83) | Mains Group B/D - animal nutrition / dairy | Yes |
| ICAR established 1929 (Q97) | Prelims General Agriculture - ICAR system and KVKs | Yes |
| Soil pH (Q99), boron deficiency (Q92) | Prelims General Agriculture and Mains Group A - soil science | Yes |

## 3. What is NOT a repeated question
- The AgriDots reconstruction is **not** the same paper. Its questions 1-100 are different from the official scan, so none of its questions are listed here as "repeated PYQs".
- No question from 2016 should be memorised as an answer for 2026: the 2026 paper is set from the new 28.09.2026 syllabus, and 2016 current-affairs answers (RBI Governor, award winners, NITI Aayog chairperson) are outdated.
'''
R(md, 'Repeated_Questions/Repeated_Concepts_2016.md', 'Repeated_Questions/Repeated_Concepts_2016.pdf', 'Repeated Concepts - Inside the 2016 Paper and Across Documents')

# ---- top 100 priority topics
md = '''# Top 100 Priority Topics - Evidence-Ranked (2016) plus Syllabus-Expected

> **Honesty note:** "Top 100" here means (a) every fine topic actually observed in the 2016 official scan, ranked by its 2016 count, followed by (b) syllabus-expected topics for which the collected papers give **no** evidence. Part (b) is flagged as "Syllabus-expected - no 2016 evidence". This is a revision-priority list, not a claim about 2026 question frequency.

## Part A - Topics observed in the 2016 official scan (evidence-backed, ranked)
| Rank | Topic | Section | Area | 2016 count | Priority |
|---|---|---|---|---|---|
'''
for i, ((sec, area, topic), ns) in enumerate(topic_rank, start=1):
    pr = 'Highest' if len(ns) >= 3 else ('High' if len(ns) == 2 else 'Standard')
    md += '| %d | %s | %s | %s | %d | %s |\n' % (i, topic, SECTION_SHORT[sec], area, len(ns), pr)
nA = len(topic_rank)
need = 100 - nA
extra = [
 ('Prelims GK', 'Environment and ecology: ecosystem, biodiversity, pollution, climate change and conventions (UNFCCC, CBD, Ramsar, CITES, Montreal)'),
 ('Prelims GK', 'Current affairs of the last 12 months (national, international, sports, awards, agriculture)'),
 ('Prelims English', 'Reading comprehension passages (explicit in the 2026 syllabus; absent in the 2016 paper)'),
 ('Prelims English', 'Sentence rearrangement, para jumbles and odd-sentence questions'),
 ('Prelims Quant', 'Data interpretation (tables, bar charts, pie charts, line graphs) and basic statistics (mean, median, mode, SD)'),
 ('Prelims Quant', 'Trigonometry: ratios, identities, heights and distances'),
 ('Prelims Quant', 'Boats and streams, pipes and cisterns, mixtures and alligation, partnership'),
 ('Prelims General Agriculture', 'Horticulture: fruits, vegetables, plantation crops and spices (2026 syllabus block)'),
 ('Prelims General Agriculture', 'Acts and regulatory bodies: Seeds Act 1966, PPV&FR Act 2001, FCO 1985, Insecticides Act 1968, FSSAI'),
]
assert nA + len(extra) == 100, (nA, len(extra))
md += '''
## Part B - Syllabus-expected topics with NO evidence in the collected papers (%d topics)
> These are drawn from the official 2026 syllabus (28.09.2026) because the only historical paper (2016) predates the current pattern and syllabus. Their inclusion here is a **syllabus-coverage recommendation**, not a frequency finding. The Mains functional-group papers (Groups A-J, 100 questions each) have **no PYQ evidence at all** - the 2016 paper had no Mains stage - so they are not listed as ranked topics here; use the official syllabus PDF, the topic-block lists in `08_STUDY_MATERIAL/T3_Technical` or `T4_Technical`, and the 30-day plan.

| Rank | Topic | Paper | Evidence status |
|---|---|---|---|
''' % len(extra)
for j, (paper, topic) in enumerate(extra, start=nA + 1):
    md += '| %d | %s | %s | Syllabus-expected - no 2016 evidence |\n' % (j, topic, paper)

md += '''
## Priority rules used
- **Highest (2016 count >= 3):** revise first - these were the most represented topics in the 2016 paper.
- **High (2016 count = 2):** revise next.
- **Standard (2016 count = 1):** cover through the syllabus checklist, not because of frequency.
- **Syllabus-expected:** cover because the official 2026 syllabus lists them; do not skip them for lack of PYQ evidence.
'''
R(md, 'Important_Topics/Top_100_Priority_Topics.md', 'Important_Topics/Top_100_Priority_Topics.pdf', 'Top 100 Priority Topics - Evidence-Ranked (2016) plus Syllabus-Expected')

# ---- difficulty analysis
md = '''# Difficulty and Question-Pattern Observations - 2016 Official Scan (Historical Reference)

> **Nature of this document:** a qualitative judgement made by reading the 100 questions of the 2016 scanned booklet (English version, Code 01). Difficulty is not an official ASRB statistic. No cut-off, no score distribution and no candidate response data are available, so no "difficulty index" is claimed.

## 1. Overall character of the 2016 paper
- **Direct, single-fact recall dominated**, especially in General Knowledge and Agriculture ("Who discovered PCR?", "National animal", "Red rot of sugarcane is caused by", "Year ICAR was established"). Most technical questions were one-line recall of a term, scientist, disease-agent or definition rather than multi-step reasoning.
- **Mathematics was arithmetic-heavy and time-friendly:** profit and loss (5 questions), percentage, simple/compound interest, time-work, trains, mensuration and simplification - all of the standard competitive-exam type, generally solvable in under a minute each by someone who knows the formulas. There were no data-interpretation sets, no trigonometry and no statistics questions.
- **English was rule- and vocabulary-based:** synonyms/antonyms, one-word substitution, spelling, idiom, articles, voice, phrasal verb, error spotting and fill-in-the-blank. No comprehension passage appeared in the 2016 paper (the 2026 syllabus does list comprehension).
- **A few questions were loosely worded or debatable**, e.g. Q10 "Which of the following is NOT a Fundamental Right?" where the official key itself records both B and D as correct, and Q39 (fill in the blank with two words) where the intended pair is not obvious without the key. Expect some tolerance for ambiguity in any exam and do not panic over one doubtful question.
- **Bilingual paper:** the booklet prints Hindi and English versions; the English Section B note in the scan points to questions 21-40 printed in English within the Hindi pages. In 2026 the Prelims is bilingual except General English; the Mains paper language is as per the notification/syllabus.

## 2. Indicative difficulty by section (author's judgement only)
| Section | Recall vs reasoning | Indicative difficulty (judgement) | Time pressure in 2016 (2-hour single paper) |
|---|---|---|---|
| General Knowledge (20) | Mostly recall; 4-5 current-affairs-linked to 2016 | Easy to moderate | Low |
| General English (20) | Rule application and vocabulary | Easy to moderate | Low to moderate |
| Mathematics (20) | Formula application, short calculations | Easy to moderate | Moderate |
| General Agriculture Part I (25) | Direct recall | Easy to moderate (for an agriculture graduate) | Low |
| Agriculture Code 01 Part II (15) | Direct recall plus a few applied (chromatography, embryo culture, boron deficiency) | Moderate | Moderate |
| Library Science / Engineering Code 02-03 (not analysed in detail) | Recall and applied | Moderate | Moderate |

## 3. Common question patterns observed
1. **"Who/Where/Which" one-liners** on scientists, discoveries, national symbols, institutions and years.
2. **Disease - pathogen matching** (red rot - Colletotrichum falcatum; wheat rust - Puccinia graminis tritici; papaya collar rot).
3. **Terminology and definitions** (alleles, gene library, emasculation, pest, diffusion of innovation, law of limiting factor).
4. **Standard arithmetic templates** (CP of x = SP of y; work equivalence; sum doubles in t years).
5. **Grammar transformation** (active to passive) and **article insertion**.
6. **Vocabulary items** (synonym, antonym, one-word substitution, spelling, idiom).

## 4. What this means for 2026 preparation
- The 2016 paper cannot be used to predict the 2026 difficulty: the 2026 Prelims is a 60-minute, 100-question CBT with 25 questions each from GK, English, Quantitative Aptitude and General Agriculture, and Mains is a 2-hour, 100-question, 300-mark functional-group paper (with -1 per wrong answer as stated in the notification).
- Speed matters far more in the 2026 Prelims (0.6 minute per question) than in the 2016 paper. Practise timed sectional tests (see `09_PRACTICE_QUESTIONS/Mock_Tests/`).
- Accuracy matters in the 2026 Mains (-1 per wrong answer on a 3-mark question). Blind guessing is costly; see the decision rule in `08_STUDY_MATERIAL/Revision_Notes/Last_7_Days_And_Exam_Day_Timer_Strategy.pdf`.

## 5. Honest limitations
- Difficulty labels above are **not** official and **not** derived from candidate data.
- Only one historical paper was analysed, and only its English text as legible in the scan.
- There is **no T-4 paper** in the evidence base; nothing here is claimed for T-4.
'''
R(md, 'Difficulty_Analysis/Difficulty_And_Pattern_Observations_2016.md', 'Difficulty_Analysis/Difficulty_And_Pattern_Observations_2016.pdf', 'Difficulty and Question-Pattern Observations - 2016 Official Scan (Historical Reference)')
print('gen_pyq done')
