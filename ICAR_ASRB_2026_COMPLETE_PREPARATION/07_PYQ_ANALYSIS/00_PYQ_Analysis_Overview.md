# PYQ Analysis - Overview, Evidence Base and Method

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
