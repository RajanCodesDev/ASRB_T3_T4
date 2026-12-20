# -*- coding: utf-8 -*-
import os, io, sys
sys.path.insert(0, os.path.dirname(__file__))
from data_official import REPO, RESEARCH_DATE_LONG

R = {
'01_OFFICIAL_NOTIFICATIONS': '''# 01 - Official Notifications (downloaded, verified)

Official ASRB documents for the Centralized Combined Examination-2026 (T-3 and T-4). Verified on 20 December 2026.

| File | Date | What it is |
|---|---|---|
| `Combined_Notification/ASRB_2026_Notification_2026-11-11.pdf` | 11.11.2026 | Main notification F. No. 2(2)/2025-Exam (34 pages) - posts, vacancies, rules, scheme, Annexures I-VIII |
| `Combined_Notification/ASRB_2026_Notification_2026-11-11_HomePageCopy_with_Cover.pdf` | 11.11.2026 | Home-page copy of the same notification with cover/Hindi page (35 pages); preserved as a separate version, not overwritten |
| `Recruitment_Updates/ASRB_2026_Notice_Application_Extension_2026-12-17.pdf` | 17.12.2026 | Scanned notice F. No. 2(2)/2025-Exam (Pt-II): last date of online form registration extended to **31.12.2026, 11:59 PM**. It does not restate the fee-payment or correction-window dates. |
| `Recruitment_Updates/ASRB_2026_Notice_Fisheries_Eligibility_2026-12-18.pdf` | 18.12.2026 | Notice F. No. 7(31)/2026-Exam: **provisional** eligibility for Fisheries Science (Group C) - B.Sc. Aquaculture, B.Sc. Zoology, B.Sc. Industrial Fisheries, B.Sc. Zoology (Model 2 Aquaculture), following Kerala HC order dated 16.12.2026 (WP(C) 43825/2026) |
| `Corrigendum/README.md` | - | Records that **no corrigendum** to the 11.11.2026 notification was found as on 20.12.2026 |
| `T3_Notification/README.md`, `T4_Notification/README.md` | - | Record that there are **no separate** T-3 or T-4 notifications: one combined notification covers both posts |

Source URLs, publication dates and verification status are in `../12_SOURCE_REGISTER/Verified_Sources.xlsx` (SRC-01 to SRC-04). If ASRB issues a new notice, save it here without deleting the earlier versions and update the register.
''',
'02_EXAM_DATES_AND_TIMINGS': '''# 02 - Exam Dates and Timings (status as on 20 December 2026)

| File | What it is |
|---|---|
| `ASRB_2026_Schedule_Status_T3_T4_2026-12-20.pdf` / `.md` | Every date and timing item for T-3 and T-4 with its status label (OFFICIALLY CONFIRMED / TENTATIVE / NOT ANNOUNCED / UNRESOLVED) and the official source |
| `Exam_Day_Instructions/ASRB_2026_Exam_Day_Instructions_From_Notification.pdf` / `.md` | Exam-day instructions reproduced from the notification: documents to carry, prohibited items, PwBD scribe, answer-key objections, conduct rules |
| `Admit_Card/README.md` | Status: admit card NOT ANNOUNCED (notification: available on asrb.gov.in only, about one week before the exam) |
| `T3_Exam_Schedule/README.md`, `T4_Exam_Schedule/README.md` | Status: the exam is common to both posts; Prelims tentatively February 2027 (exact date NOT ANNOUNCED), Mains date NOT ANNOUNCED, reporting/gate/shift timings NOT ANNOUNCED |

**Bottom line:** the only confirmed dates are the notification (11.11.2026), the application window (18.11.2026 to 31.12.2026, 11:59 PM, extended) and the syllabus OM (28.09.2026). The Preliminary CBT is tentatively in **February 2027**; the exact date will be announced on asrb.gov.in. Never assume a shift or reporting time - read the admit card.
''',
'03_OFFICIAL_SYLLABUS': '''# 03 - Official Syllabus (ICAR OM dated 28.09.2026)

The syllabus is **common to T-3 and T-4**. It was notified by ICAR OM F. No. TS-19(6)/2024-Estt.IV (E-332924) dated 28.09.2026 and is published by ASRB. In case of any discrepancy, the English version is final (as stated in the notification).

| File | Type | What it is |
|---|---|---|
| `English_Syllabus/T3T4_Syllabus_Official_English_2026.pdf` | Official download (SRC-05) | The official English syllabus, 35 pages: Annexure-I scheme and marking; Annexure-II Preliminary syllabus and Mains syllabi for Groups A-J |
| `Hindi_Syllabus/T3T4_Syllabus_Official_Hindi_2026.pdf` | Official download (SRC-06) | The official Hindi syllabus, 47 pages (link printed in the notification) |
| `T3/T3_Syllabus_Official_2026.pdf`, `T4/T4_Syllabus_Official_2026.pdf` | Official download (copy) | The same official English syllabus placed under the naming convention for each post - not separate syllabi |
| `T3/T3_Complete_Syllabus.pdf` | Generated compilation | Cover + scheme + common Preliminary syllabus + all ten T-3 group syllabi (A-J), extracted from the official PDF |
| `T4/T4_Complete_Syllabus.pdf` | Generated compilation | Cover + scheme + common Preliminary syllabus + the five T-4 group syllabi (A, B, C, D, J) |
| `Common_Preliminary/Common_Preliminary_Syllabus.pdf` | Generated compilation | The common Paper-I (Preliminary) scheme and syllabus |
| `Functional_Groups/Functional_Group_Syllabus.pdf` | Generated compilation | Paper-II syllabus for the functional groups A-J |
| `English_Syllabus/T3T4_Syllabus_Cleaned_Searchable_2026.md` | Generated, derived | Cleaned, searchable text of the syllabus; `Functional_Groups/Functional_Group_Syllabus_Cleaned_Searchable.md` is a copy |
| `English_Syllabus/T3T4_Syllabus_Structured_2026.json` | Generated, derived | Structured syllabus (groups, preliminary paragraphs, units) used to build the syllabus tracker rows |

**Caution:** the official PDF's text layer is partly OCR-derived and some unit numbers are displaced. The compilations and the cleaned/structured files are convenience copies - always verify wording and numbering against the official PDF.
''',
'04_EXAM_PATTERN_AND_MARKING': '''# 04 - Exam Pattern, Marking and Comparison

All files in this folder are **generated study aids** compiled from the official notification (11.11.2026) and syllabus OM (28.09.2026); they are not official publications.

| File | What it covers |
|---|---|
| `T3/T3_Exam_Pattern_And_Marking_Scheme.pdf` / `.md` | T-3 post snapshot, two-stage scheme, Prelims and Mains pattern, marking formulas, qualifying and shortlisting rules, vacancy table, group list, ambiguity notes, sources |
| `T4/T4_Exam_Pattern_And_Marking_Scheme.pdf` / `.md` | The same for T-4, including the category-wise vacancy table and the five-group restriction |
| `Comparison/T3_vs_T4_Exam_Comparison.pdf` / `.md` | Head-to-head comparison of T-3 and T-4 and factual answers to common questions |

**Quick reference**
- **Prelims (Paper-I, common):** 100 Q (GK 25, General English 25, Quantitative Aptitude 25, General Agriculture 25), 60 minutes, +1 per correct, **-0.25 per wrong**, no rounding. Qualifying: UR 30%, EWS/OBC 25%, SC/ST/PwBD 20%. Shortlisting 1:15 of group vacancies, category-wise. Qualifying only; used for shortlisting and tie-breaking.
- **Mains (Paper-II):** 100 Q x 3 marks = **300 marks**, 120 minutes, **-1 per wrong answer**, syllabus of the chosen functional group. Merit and selection are based on Mains only; no interview.
- **Wording ambiguity:** the notification says "1/3 marks (i.e. 1 marks)" per wrong answer; the syllabus OM says "1 mark i.e 0.33%o per wrong answer". One-third of 3 marks = 1 mark is used in every formula here. Follow any ASRB clarification.
''',
'07_PYQ_ANALYSIS': '''# 07 - Previous-Year Analysis (HISTORICAL REFERENCE ONLY: 2016 official-scan paper)

**Read this first.** This folder analyses **one** historical paper: the 2016 T-3 CCIITA booklet scan (100 questions) with the official Part-I key (Q1-85). The 2016 examination was a single 2-hour written paper under an **old scheme**, not the 2026 two-stage CBT. Nothing here is a prediction of the 2026 paper, and no "top-200 based on PYQ evidence" is claimed.

The **AgriDots 2016 PDF is excluded** from every count in this folder: it is a third-party reconstruction with a different question set from the official scan (classification D). Both documents only share the section arithmetic.

| File | What it is |
|---|---|
| `00_PYQ_Analysis_Overview.pdf` / `.md` | Summary of what was analysed, the classification of the 2016 material, headline observations and limitations |
| `Historical_2016_Official_Scan_Question_Map.csv` | All 100 questions of the official scan: number, section (GK/ENG/MATH/AGRI-I/AGRI-II), area, fine topic, stem summary, official key (Q1-85; Q10 = B+D) |
| `Topic_Frequency/Subject_Wise_Distribution_2016.pdf` / `.md` | Section-wise and area-wise distribution of the 100 questions |
| `Topic_Frequency/Topic_Wise_Frequency_2016.pdf` / `.md` | Fine-topic frequency counts (91 distinct topics) |
| `Repeated_Questions/Repeated_Concepts_2016.pdf` / `.md` | Concepts that recurred within the 2016 paper |
| `Important_Topics/Top_100_Priority_Topics.pdf` / `.md` | 91 topics observed in 2016 plus 9 syllabus-expected topics flagged as having no 2016 evidence |
| `Difficulty_Analysis/Difficulty_And_Pattern_Observations_2016.pdf` / `.md` | Paper structure, section weight and difficulty observations for 2016 |

Source: `../05_PREVIOUS_YEAR_QUESTION_PAPERS/Combined_Examinations/T3_2016_CCIITA_Question_Paper_Scan_UnofficialHost.pdf` and `../06_OFFICIAL_ANSWER_KEYS/T3/ASRB_Official_Answer_Key_2016_T3_PartI_Scan_UnofficialHost.pdf`. Part-II (Q86-100) keys are not in the collected extract and are marked unavailable.
''',
'08_STUDY_MATERIAL': '''# 08 - Study Material (ORIGINAL AI-ASSISTED NOTES - NOT OFFICIAL)

Everything in this folder was written for this repository on 20 December 2026 to cover the official 2026 syllabus. It is **not** ASRB/ICAR material, **not** copied from coaching material or paid books, and may contain errors - verify doubtful facts against standard textbooks.

| Folder | Contents |
|---|---|
| `General_Knowledge/` | Notes for the Prelims General Knowledge section (polity, history, geography, economy, science, environment, static GK, current-affairs framework), with practice pointers |
| `General_English/` | Grammar rules, vocabulary builders, idioms, error spotting, comprehension approach |
| `Quantitative_Aptitude/` | Arithmetic, algebra, geometry, mensuration, trigonometry, statistics and data interpretation with worked formulas |
| `General_Agriculture/` | Agriculture and allied-fields basics at the level required for the Prelims General Agriculture section |
| `T3_Technical/` | T-3 Mains notes: a compendium plus one file per functional group A-J (Agriculture, Animal Science, Fisheries Science, Social Science/Home Science, Civil, Agricultural, Electrical, Electronics & Instrumentation Engineering, Library & Information Science, Information Technology) |
| `T4_Technical/` | T-4 Mains notes: a compendium plus one file for each applicable group A, B, C, D, J (same official syllabus as T-3) |
| `Revision_Notes/` | `Formula_Sheet_Quant_Aptitude_And_Agriculture.pdf`, `Rapid_Revision_150_One_Liners.pdf`, `Error_Log_And_Revision_Register_Template.pdf`, `Last_7_Days_And_Exam_Day_Timer_Strategy.pdf` |

Each topic is available as a PDF (for reading/printing) and a Markdown twin (for search and editing). Start with the official syllabus in `../03_OFFICIAL_SYLLABUS/`; use these notes as a revision companion, not as a substitute for a standard textbook where depth is needed.
''',
'11_TRACKERS_AND_DASHBOARD': '''# 11 - Trackers and Dashboard

All workbooks are prefilled **only** with structure, labels and formulas. No fake study data is entered; you fill in the white input cells and the green cells calculate automatically.

| File | Sheets |
|---|---|
| `ICAR_ASRB_2026_Exam_Performance_Tracker.xlsx` | **10 sheets:** Daily Study Tracker; T-3 Syllabus Completion; T-4 Syllabus Completion; Preliminary Mock Tests; T-3 Mains Mock Tests; T-4 Mains Mock Tests; Weak Topics; PYQ Completion; Revision Tracker; Overall Performance Dashboard |
| `Study_Tracker.xlsx` | Daily Study Log + Phase Summary (Days 1-7, 8-14, 15-21, 22-26, 27-30, automatic) |
| `Mock_Test_Tracker.xlsx` | Prelims Mocks; T-3 Mains Mocks; T-4 Mains Mocks; Score Dashboard (automatic) |
| `Syllabus_Completion.xlsx` | T-3 Syllabus; T-4 Syllabus; Group Summary (automatic coverage and mastery %) |
| `PYQ_Tracker.xlsx` | PYQ & Practice Log; Paper Register (what each paper is and is NOT) |

## Fields and formulas

- **Daily Study Tracker columns:** Date, Day No (1-30), Paper Type (Prelims/Mains), Subject/Functional Group, Topic/Block, Study hours, Questions attempted, Correct, Incorrect, Unattempted (auto), Accuracy (auto), Marks (auto), Time taken, Weaknesses, Next revision date, Revised?
- **Marks formula:** Prelims row: `Correct - 0.25 x Incorrect`; Mains row: `3 x Correct - 1 x Incorrect`. Unattempted = Attempted - Correct - Incorrect. Accuracy = Correct / Attempted.
- **Mock sheets:** enter section-wise or total Correct and Wrong; Total Attempted, Correct, Wrong, Unattempted, Score = Correct - 0.25 x Wrong (Prelims) or 3 x Correct - 1 x Wrong (Mains), Max Marks, Accuracy and Gap to target are automatic.
- **Syllabus sheets:** one row per preliminary block / numbered unit from the official syllabus, with status (Not started / In progress / Revised / Mastered), confidence 1-5 and revision dates.
- **Weak Topics:** error log with cause, correction and status (close a topic only after two consecutive correct fresh attempts).
- **PYQ Completion and PYQ_Tracker:** the historical 2016 items and the AI-original practice items are listed separately with their classification; nothing is labelled a PYQ unless it is the historical official 2016 paper.
- **Dashboard:** every number is a formula reading the other sheets and stays blank/0 until you log data.

**Blank is honest.** The "target 90%+" is your own practice target (Prelims 90+/100, Mains 270+/300), not an official cut-off. Official facts (marking, qualifying marks, negative-marking ambiguity, date status) are repeated on the dashboard and in `../04_EXAM_PATTERN_AND_MARKING/`.
''',
}
for folder, text in R.items():
    io.open(os.path.join(REPO, folder, 'README.md'), 'w', encoding='utf-8', newline='\n').write(text)
print('readmes written', len(R))
