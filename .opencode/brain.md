# Brain / Context Model — ICAR-ASRB 2026 (T-3 & T-4)

> Living context file. Any agent working in this repo MUST read this file first and UPDATE it at the end of every response (append a dated entry under "Session log" and refresh any stale facts). Keep it committed and pushed to git.

Last updated: 24 December 2026 (research cut-off 20 December 2026).

## 1. Project identity
- Repo: https://github.com/RajanCodesDev/ASRB_T3_T4 (branch `main`)
- Local path: `C:\Users\shive\Desktop\AsrbT3_T4`
- Objective: complete, verified, offline preparation repository for the **ICAR-ASRB Centralized Combined Examination 2026** covering BOTH Technical Assistant (T-3, ICAR Institutes) and Senior Technical Assistant (T-4, KVKs of ICAR).
- Research cut-off / as-on date: **20 December 2026**. All "as on" statements use this date.

## 1b. User's chosen path (recorded 2026-12-22)
- Functional group chosen: **J — Information Technology** (valid for both T-3 and T-4).
- Posts applied: **Senior Technical Assistant (T-4) and Technical Assistant (T-3)** (both posts; single group J, combined application fee).
- Current focus: **Paper 1 (Preliminary)** preparation. Paper 2 (Mains, group J) will be taken up later.
- Quiz system: 4 Paper-1 subject topics added (P1-GK, P1-ENG, P1-QA, P1-AGRI) plus 97 functional-group/Mains topics. Progress: GA-P01 done (83.33%); 100 pending total (101 topics now). Full-subject daily quiz exports are archived separately in `QUIZ_SYSTEM/daily_quiz_results/` and do NOT change topic progress (one 60-Q daily quiz result saved: 2026-12-24, 33/60 = 55%).

## 2. Where we are (status)
- Repository build COMPLETE and validated (original build: 216 files, 90 PDFs, 9 Excel workbooks, 0 validation problems). Current prep tree after quiz-system, guide and daily-quiz archive additions: 233 files, 93 PDFs, 9 Excel workbooks (0 validation problems).
- ZIP created: `ICAR_ASRB_2026_COMPLETE_PREPARATION.zip` (233 entries, ~35.4 MB), integrity check passed.
- Git: committed and pushed to `origin/main` (latest `3932183`). `.gitignore` excludes `_research/venv/`.
- Root `README.md` indexes the whole project. Preparation repo has its own `README.md`.
- No recurring monitoring automation exists (Chrome browse extension installed but paired-offline). Do NOT claim monitoring is active.

## 3. Key verified facts (as on 20.12.2026)
- Notification: F. No. 2(2)/2025-Exam dated **11.11.2026** — single combined notification; no separate T-3/T-4 notification; **no corrigendum** issued.
- **NEW (found 23.12.2026):** Addendum notice dated 23.12.2026 on the ASRB home page — "amendment of educational qualification and extension of the last date of online application" for the T-3/T-4 Centralized Combined Examination-2026. Downloaded as SRC-14 (single scanned page, no text layer; body NOT yet read; high-res PNG in Evidence). Its effect on eligibility and the application last date is UNVERIFIED. The 31.12.2026 application date must not be assumed to have changed until the notice is read. Does not appear to be a syllabus update.
- Application window: 18.11.2026 to **31.12.2026, 11:59 PM** (extended by notice dated 17.12.2026). Fee-payment and correction-window dates after extension are UNRESOLVED.
- Syllabus: ICAR OM F. No. TS-19(6)/2024-Estt.IV (E-332924) dated **28.09.2026** — common to T-3 and T-4 (English 35 pp, Hindi 47 pp).
- Vacancies (tentative): T-3 **1,254** (all 10 groups A–J); T-4 **139** (only A, B, C, D, J). Total 1,393. Pay Level 5 (T-3) / Level 6 (T-4).
- Prelims (Paper-I, common, qualifying): GK 25 + English 25 + Quant 25 + General Agriculture 25 = 100 Q, 60 min, +1 / −0.25. Qualifying: UR 30%, EWS/OBC 25%, SC/ST/PwBD 20%. Shortlisting 1:15 of group vacancies, category-wise.
- Mains (Paper-II, merit only): 100 Q × 3 = 300 marks, 120 min, −1 per wrong answer, group-specific syllabus. No interview.
- Prelims date: **February 2027 (TENTATIVE, exact NOT ANNOUNCED)**. Mains date, admit card, city intimation, shift/reporting/gate timings, answer keys, results: NOT ANNOUNCED.
- Age: 21–30 years as on closing date (relaxations per rules). Fee: UR Rs. 300 (one post)/Rs. 600 (both); EWS/OBC Rs. 150/Rs. 300; SC/ST/PwBD/Women/Transgender/Ex-Servicemen NIL.
- Fisheries (Group C) provisional eligibility notice 18.12.2026 (Kerala HC order 16.12.2026, WP(C) 43825/2026): B.Sc. Aquaculture, B.Sc. Zoology, B.Sc. Industrial Fisheries, B.Sc. Zoology (Model 2 Aquaculture) provisionally permitted; fees non-refundable.
- Contact: t3t42026@asrb.gov.in; 011-25846166 / 25848172 (Extn. 314).

## 4. Historical (2016) facts
- ASRB notice dated 02.06.2016: T-3 common written exam held 17.07.2016, 10:00–12:00, 52 ICAR institutes (single 2-hour paper). Hosted by ICAR-CRIDA (TLS expired; downloaded with curl -k).
- 20-page helpBIOTECH scan on Google Drive = bilingual (Hindi + English) CCIITA-2016 booklet (18 pages) + 2-page signed Part-I answer key (Q1–85, dated 02.08.2016, Q10 = B+D). Classified A-equivalent (paper scan) / B-equivalent (key scan), marked Unverified (unofficial host).
- AgriDots 2016 PDF = third-party reconstruction with a DIFFERENT question set (classification D); excluded from all frequency counts. The two only share section arithmetic.
- Part-II (Q86–100) keys for Codes 01–04 are NOT in the collected extract → unavailable.
- No authentic T-4 PYQ exists for any year.

## 5. Ambiguities (recorded, not resolved)
- AMB-01 Mains negative marking wording: "1/3 marks (i.e. 1 marks)" vs "1 mark i.e 0.33 per wrong answer". Used: 1 mark (one-third of 3) per wrong answer.
- AMB-02/AMB-03 Fee-payment and correction-window dates after the 17.12.2026 extension: UNRESOLVED.
- AMB-04 Tie-break: Mains aggregate, then Prelims marks, then Prelims Quantitative Aptitude marks, then older age / alphabetical.
- AMB-05 2016 Q10 key = B+D.
- AMB-06 Which 2016 document is genuine: scan (primary, A-/B-equivalent) vs AgriDots (D, excluded).

## 6. Repository structure (13 folders)
01_OFFICIAL_NOTIFICATIONS, 02_EXAM_DATES_AND_TIMINGS, 03_OFFICIAL_SYLLABUS, 04_EXAM_PATTERN_AND_MARKING, 05_PREVIOUS_YEAR_QUESTION_PAPERS, 06_OFFICIAL_ANSWER_KEYS, 07_PYQ_ANALYSIS, 08_STUDY_MATERIAL, 09_PRACTICE_QUESTIONS, 10_30_DAY_STUDY_PLAN, 11_TRACKERS_AND_DASHBOARD, 12_SOURCE_REGISTER, 13_FINAL_REPORT.
- `08_STUDY_MATERIAL/` has General_Knowledge, General_English, Quantitative_Aptitude, General_Agriculture, T3_Technical (A–J), T4_Technical (A,B,C,D,J), Revision_Notes.
- `09_PRACTICE_QUESTIONS/`: Preliminary_MCQ, Answer_Explanations, Mock_Tests, T3_Mains_MCQ, T4_Mains_MCQ.
- `10_30_DAY_STUDY_PLAN/`: Daily_Timetable, T3_Preparation, T4_Preparation, Revision_Strategy, Exam_Strategy.
- `11_TRACKERS_AND_DASHBOARD/`: 5 xlsx (main 10-sheet tracker, Study_Tracker, Mock_Test_Tracker, Syllabus_Completion, PYQ_Tracker).
- `12_SOURCE_REGISTER/`: Verified_Sources, Download_Register, Missing_Documents, Update_History + Evidence/.
- `13_FINAL_REPORT/`: 6 report PDFs + Validation_Report.txt.

## 7. Source registers
- `Verified_Sources.xlsx`: SRC-01..SRC-13, status labels, ambiguities, verification method.
- `Download_Register.xlsx`: download attempts (incl. rejected/irrelevant), downloaded files with SHA-256 + page counts, full file inventory (216 files).
- `Missing_Documents.xlsx`: 19 missing/unavailable items + "What IS available" sheet.
- `Update_History.xlsx`: version history + "Monitoring Status" (no automation).

## 8. Conventions / rules for agents
- NEVER fabricate dates, timings, PYQs, links or documents. Use status labels OFFICIALLY CONFIRMED / TENTATIVE / NOT ANNOUNCED / HISTORICAL REFERENCE.
- Do not label unofficial/coaching/memory-based papers as official PYQs; do not download pirated/paid copyrighted material.
- Preserve earlier official notifications (never overwrite without retaining original).
- Keep study material/practice MCQs clearly labelled original/AI-generated where not official.
- Do not claim top-200 MCQs based on PYQ evidence; do not guarantee 90%+; do not claim T-4 PYQs exist; do not claim monitoring is active.
- Syllabus OM dated 28.09.2026 is common to both posts — do not artificially differentiate.
- Mains negative marking: 1 mark per wrong answer (one-third of 3); document the wording ambiguity.
- T-3 and T-4 share one preliminary paper; Mains is functional-group-specific; T-4 has vacancies only in A, B, C, D, J.
- AgriDots reconstruction is a different question set from the official scan → classification D, excluded from frequency counts.
- Research cut-off everywhere: 20 December 2026.

## 9. Environment / tooling
- Python venv at `_research/venv/Scripts/python.exe` (has requests, bs4, pymupdf, pypdf, reportlab, openpyxl, xlsxwriter, docx, PIL). Global pip unavailable.
- Use `curl.exe -k` where host TLS cert expired (asrb.gov.in, icar-crida.res.in); asrb.org.in unreachable.
- PowerShell has no heredoc; write temp `.py` files with the write tool and run them; set `$env:PYTHONIOENCODING='utf-8'` before printing Unicode.
- ReportLab tables fail (LayoutError) if one cell text is huge — split long lists into one row per item.
- `build/` helper scripts `_patch*.py`, `_sheet.py` are temporary and can be deleted before final inventory (currently still present; harmless).
- `data_pyq.py` has an unused `K = list(...)` line (harmless); real key is `KEY_TEXT`.

## 10. Git
- Remote: https://github.com/RajanCodesDev/ASRB_T3_T4.git (branch `main`).
- `.gitignore` excludes `_research/venv/`.
- Commit style: descriptive messages; push after committing. Auth configured globally (Shivendra Rajan / shivendrarajan10@gmail.com).

## 11. Open / next steps (if continuing)
- No further build work is required; repository is complete and validated.
- If ASRB publishes new info: save PDF to the relevant folder without overwriting; add rows to Verified_Sources/Download_Register; update Missing_Documents; add Update_History row; update 02_EXAM_DATES_AND_TIMINGS and regenerate if needed; commit+push.
- If the user asks for automatic monitoring: create a real recurring check (automation tool) first, then claim it is active. Do not claim otherwise.
- Browser: Chrome browse extension installed via official script but paired-offline; research used direct HTTP + PyMuPDF.
- Optional cleanup: delete `build/_patch*.py` and `build/_sheet.py` (harmless). Not required.

## Session log
- 2026-12-20: Full research + build completed. 216 files, 90 PDFs, 9 xlsx. Validation 0 problems. ZIP created (33.67 MB). Committed and pushed to origin/main (3932183). Root README.md added. `.opencode/` brain + AGENTS.md created.
- 2026-12-20: Fetched HN top story on request: "Block Anthropic traffic from your websites" (github.com/lexuge), 793 points.
- 2026-12-20: Created `.opencode/brain.md` and `AGENTS.md`; committed and pushed.
- 2026-12-20: Discovered the ZIP had been dropped from the repo (commit 56dcce9 deleted it). Recreated `ICAR_ASRB_2026_COMPLETE_PREPARATION.zip` (33.67 MB, 216 entries, integrity OK) via `validate.py --zip`. Re-adding to git and pushing.
- 2026-12-21: Built quiz system: 97 topic-wise syllabus topics, progress.json + syllabus_topics.md (✅/🔴), results/ dir, README, build/quiz_save_result.py helper, and /generate-test skill. Documented in AGENTS.md (section 6b). All pending (97 🔴). ZIP etc. untouched.
- 2026-12-21 (chat context saved): User asked "are pyqs here?" — answered: only one historical 2016 T-3 paper scan + Part-I key (unofficial host, HISTORICAL REFERENCE) and an AgriDots third-party reconstruction (classification D); no T-4 PYQ; no 2026 PYQ. User then requested a quiz system: 15 questions per syllabus topic, topic-wise breakdown, JSON result saving, /generate-test skill, ✅/🔴 progress tracking. Implemented and pushed (5f44ac4). User asked to save chat context in brain — this entry. No new file changes beyond this brain update.
- 2026-12-21: User reported "/gennerate test is not coming in search". Root cause: skill existed but no slash-command wrapper. Created `.opencode/commands/generate-test.md` (frontmatter + "Load the generate-test skill" + $ARGUMENTS) so `/generate-test` appears as a slash command. Verified skill loads via skill tool. Explained exact invocation. No other file changes.
- 2026-12-21: User invoked /generate-test and chose topic GA-P01. Presented the existing 15-question JSON test (QUIZ_SYSTEM/tests/GA-P01.json). Awaiting user's answers/results in JSON to save and mark ✅.
- 2026-12-21: User reported "difficulty Invalid option: expected one of easy|medium|hard". Fixed top-level test `difficulty` from "mixed" to "medium" in GA-P01.json and gen_sample_quiz_json.py; updated skill to require a valid difficulty. Committed and pushed.
- 2026-12-22: User submitted ExamForge result export for GA-P01: 13/15 (83.33%), 2 wrong (q1 ecosystem tools, q15 climate conventions). Saved result JSON to QUIZ_SYSTEM/results/GA-P01.json, ran quiz_save_result.py -> GA-P01 marked ✅, progress 1 done / 96 pending. Fixed helper's Unicode print crash (ASCII-safe output). Committed and pushed.
- 2026-12-22: User asked for difficult trap-heavy questions with fixed ratio 7 Hard / 4 Medium / 3 Easy per 15, maintained for larger pools, and analysis of traps/hard ones from PYQ and related exams. Created 07_PYQ_ANALYSIS/Traps_And_Hard_Questions_Analysis_2016.pdf (trap categories, hard-question design rules, related-exam traps, ratio scaling). Updated skill and AGENTS.md to enforce the ratio and trap styles. Committed and pushed.
- 2026-12-22: User stated they are preparing for Paper 1 (Preliminary) now; functional group J (Information Technology); applied for both T-4 and T-3. Added 4 Paper-1 subject topics (P1-GK, P1-ENG, P1-QA, P1-AGRI) to progress.json and syllabus_topics.md (101 topics total). Updated brain (1b) and AGENTS.md (6b). Paper 2 (Mains) topics remain pending for later. Committed and pushed.
- 2026-12-22: User invoked /generate-test again and chose GA-P02. Presented the 15-question JSON test (QUIZ_SYSTEM/tests/GA-P02.json). Awaiting user's results in JSON.
- 2026-12-23: User invoked /generate-test and chose P1-QA. Presented 15-question JSON test (QUIZ_SYSTEM/tests/P1-QA.json; 8 Hard / 4 Medium / 3 Easy, trap-heavy). Awaiting user's results in JSON.
- 2026-12-22: User asked for 25 questions for P1-AGRI (Paper 1 General Agriculture) with 7:4:3 ratio scaled (12 Hard / 7 Medium / 6 Easy) and trap-heavy style. Generated QUIZ_SYSTEM/tests/P1-AGRI-25q.json (25 Q) and presented it. Awaiting user's results in JSON. Updated skill/AGENTS/brain with ratio+trap rules (already pushed f6b496a).
- 2026-12-23: User asked "check and tell if syllabus has been updated". Re-checked ASRB home page (webfetch) on 23.12.2026 and found a NEW addendum notice (SRC-14) dated 23.12.2026 about amendment of educational qualification + extension of online application last date. Downloaded PDF (scanned, no text layer), rendered high-res PNG to Evidence, updated Evidence README, Recruitment_Updates README, registers (SRC-14, DL-16, MIS-20, downloaded-file + inventory), root README, and brain. Syllabus OM 28.09.2026 is UNCHANGED; the new notice is not a syllabus update. Body of the addendum is unread (visual read required). Cleaned up temporary build patch scripts. Re-validated (0 problems) and re-zipped (231 entries, 35.38 MB, integrity OK). Body of the addendum is unread (visual read required).
- 2026-12-21: User provided a standard JSON test schema and asked for 15 questions in that format + brain update to always use it. Generated `QUIZ_SYSTEM/tests/GA-P01.json` (15 mixed-kind questions on topic GA-P01). Updated skill (Step 3), QUIZ_SYSTEM/README.md, AGENTS.md (6b) to mandate JSON output and save to tests/. Committed and pushed.
- 2026-12-22: User asked for the syllabus of English and GK in Prelims and Mains (IT/CSE). Answered from the official 28.09.2026 syllabus: General Knowledge and General English are **Prelims-only** (Paper-I, 25 Q each); Mains Paper-II for Group J (Information Technology) contains only IT/CSE domain topics (10 units) and no separate English or GK section. No files changed except this brain entry; committed and pushed.
- 2026-12-23: User asked for the Prelims syllabus of General Agriculture and Quantitative Aptitude. Answered from official syllabus PDF pages 4–5: Quant topics (arithmetic, algebra, geometry/mensuration, trigonometry, data interpretation) and General Agriculture blocks (agro-ecosystems/crops, animal science/fisheries, farm machinery/ICT/agri-business, ICAR/KVK/institutions, agriculture laws/bodies, international organisations). No files changed except this brain entry; committed and pushed.
- 2026-12-23: User asked for Prelims subjects, time, questions and the topics to prepare inside each subject, in a PDF. Generated `ICAR_ASRB_2026_COMPLETE_PREPARATION/03_OFFICIAL_SYLLABUS/Common_Preliminary/Prelims_Subjects_Pattern_And_Syllabus.pdf` (5 pages) via `build/gen_prelims_guide_pdf.py`; added it to `03_OFFICIAL_SYLLABUS/README.md`. Covers pattern (100 Q, 100 marks, 60 min, 25 Q per section, +1/−0.25), qualifying marks, 1:15 shortlisting, and preparation breakdown for GK, English, Quant and General Agriculture. Committed and pushed.
- 2026-12-24: User submitted ExamForge export for "ASRB Prelims Daily Quiz - December 24, 2026" (60 Q, 4 sections × 15). Scored 33/60 (55%), accuracy 65.52%, 38 correct / 20 wrong / 2 unanswered, 54 min 14 s. Section marks: QA 10.5/15 (70%), English 8.75/15 (58.33%), General Agriculture 7.5/15 (50%), GK 6.25/15 (41.67%). Saved raw export + analysis to `QUIZ_SYSTEM/daily_quiz_results/2026-12-24_asrb_prelims_daily_quiz.json` and `..._analysis.md`; added folder note to QUIZ_SYSTEM/README.md and AGENTS.md (6b); appended inventory rows to Download_Register.xlsx ("Generated Deliverables"); re-validated (233 files, 0 problems) and re-zipped (233 entries). Topic progress unchanged (1 done / 100 pending). Weak clusters: GA institutions/HQs/regulators (ICRISAT/IRRI/NAARM/NBA/DPPQ&S), GK static + 2026 CA (Articles, Keoladeo, Raidak, Vallabhacharya, alkaline cell), English vocab + advanced grammar (collective noun, inversion, sentence completion), QA last four (time-work, cone CSA, trig, heights). Committed and pushed.