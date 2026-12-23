# ICAR-ASRB 2026 — T-3 and T-4 Complete Preparation Repository

Autonomous research, document collection and preparation-material repository for the **ICAR-ASRB Centralized Combined Examination 2026** (Technical Assistant T-3 in ICAR Institutes and Senior Technical Assistant T-4 in KVKs of ICAR). Research cut-off: **20 December 2026**.

Remote: https://github.com/RajanCodesDev/ASRB_T3_T4

## Top-level layout

| Path | What it is |
|---|---|
| `ICAR_ASRB_2026_COMPLETE_PREPARATION/` | The deliverable offline preparation repository (13 folders, 216 files, 90 PDFs, 9 Excel workbooks). Has its own `README.md` with full indexing. |
| `ICAR_ASRB_2026_COMPLETE_PREPARATION.zip` | ZIP archive of the repository above (33.67 MB). |
| `build/` | Python scripts that generated the repository (syllabus, pattern, study material, practice questions, PYQ analysis, plans, trackers, source registers, final reports, validation). Re-runnable with `_research/venv/Scripts/python.exe`. |
| `_research/` | Raw research inputs: downloaded official/unofficial PDFs in `incoming/`, cleaned syllabus (`syllabus_clean.json`), parsed 2016 question data, ASRB/ICAR HTML snapshots, screenshots used for verification, the original task prompt. |

## What the preparation repository contains

See `ICAR_ASRB_2026_COMPLETE_PREPARATION/README.md` for the full folder map. Summary:

- `01_OFFICIAL_NOTIFICATIONS/` — notification (2 copies), 17.12.2026 extension notice, 18.12.2026 Fisheries eligibility notice, corrigendum/README notes (no corrigendum issued).
- `02_EXAM_DATES_AND_TIMINGS/` — schedule status (Prelims tentatively Feb 2027, exact date NOT ANNOUNCED), exam-day instructions.
- `03_OFFICIAL_SYLLABUS/` — official English (35 pp) and Hindi (47 pp) syllabus OMs dated 28.09.2026 (common to T-3 and T-4), T-3/T-4 compilations, common Preliminary and functional-group compilations, cleaned/structured copies.
- `04_EXAM_PATTERN_AND_MARKING/` — T-3, T-4 pattern/marking docs and T-3 vs T-4 comparison.
- `05_PREVIOUS_YEAR_QUESTION_PAPERS/` and `06_OFFICIAL_ANSWER_KEYS/` — historical 2016 T-3 booklet scan + signed Part-I key (HISTORICAL REFERENCE, unofficial host), AgriDots third-party reconstruction (classification D, not official), 2016 ASRB notice. T-4 has no authentic PYQ.
- `07_PYQ_ANALYSIS/` — analysis of the 2016 official-scan paper only (HISTORICAL REFERENCE).
- `08_STUDY_MATERIAL/` — original AI-assisted notes (Prelims subjects, T-3/T-4 technical, revision notes).
- `09_PRACTICE_QUESTIONS/` — 200 original Prelims MCQs, 2 full-length Prelims mocks, 105 T-3 + 55 T-4 Mains sectional questions with keys/explanations (AI-original, not PYQs).
- `10_30_DAY_STUDY_PLAN/` — 30-day master plan, daily timetable, T-3/T-4 technical tracks, revision and exam-day strategy.
- `11_TRACKERS_AND_DASHBOARD/` — 9 Excel trackers with live formulas (daily study, syllabus, mocks, weak topics, PYQs, revision, dashboard).
- `12_SOURCE_REGISTER/` — `Verified_Sources.xlsx`, `Download_Register.xlsx`, `Missing_Documents.xlsx`, `Update_History.xlsx`, `Evidence/` snapshots.
- `13_FINAL_REPORT/` — `Complete_Exam_Guide.pdf`, `T3_Exam_Guide.pdf`, `T4_Exam_Guide.pdf`, `Exam_Comparison.pdf`, `Preparation_Roadmap.pdf`, `Research_Gaps.pdf`, `Validation_Report.txt`.

## Key facts (as on 20 December 2026)

- Notification: F. No. 2(2)/2025-Exam dated 11.11.2026 (single combined notification; no separate T-3/T-4 notification; no corrigendum as on 20.12.2026, but a **new Addendum Notice dated 23.12.2026** appeared on the ASRB home page — amendment of educational qualification + extension of online application last date. Downloaded as SRC-14, scanned, body not yet read; treat as unverified. See `Missing_Documents.xlsx` MIS-20).
- Application window: 18.11.2026 to 31.12.2026, 11:59 PM (extended by notice dated 17.12.2026).
- Syllabus: ICAR OM dated 28.09.2026, common to T-3 and T-4.
- Vacancies (tentative): T-3 1,254 (all 10 groups A–J); T-4 139 (only A, B, C, D, J). Pay Level 5 (T-3) / Level 6 (T-4).
- Prelims (Paper-I, common, qualifying): GK 25 + English 25 + Quant 25 + General Agriculture 25 = 100 Q, 60 min, +1 / −0.25. Qualifying: UR 30%, EWS/OBC 25%, SC/ST/PwBD 20%. Shortlisting 1:15 group-wise, category-wise.
- Mains (Paper-II, merit only): 100 Q × 3 = 300 marks, 120 min, −1 per wrong answer, group-specific syllabus. No interview.
- Preliminary CBT: tentatively February 2027 (exact date NOT ANNOUNCED). Mains date, admit card, city intimation, shift timings, answer keys, results: NOT ANNOUNCED.
- Fee: UR Rs. 300 one post / Rs. 600 both; EWS/OBC Rs. 150 / Rs. 300; SC/ST/PwBD/Women/Transgender/Ex-Servicemen NIL.
- Age: 21–30 years as on closing date (relaxations as per rules).

## Status labels used throughout

OFFICIALLY CONFIRMED / TENTATIVE / NOT ANNOUNCED / HISTORICAL REFERENCE. Unknown items are recorded in `Missing_Documents.xlsx` rather than guessed.

## Rebuilding the generated files

Scripts live in `build/` and use `_research/venv/Scripts/python.exe` (Python with requests, bs4, pymupdf, openpyxl, reportlab, docx). Run in order: `gen_syllabus.py`, `gen_pattern_schedule.py`, `gen_study_material.py`, `gen_pyq.py`, `gen_practice.py`, `gen_plan.py`, `gen_excels.py`, `gen_registers.py`, `gen_readmes.py`, `gen_final_reports.py`, `validate.py` (add `--zip` to repack).

## Credits / honesty notes

- Official documents were downloaded from asrb.gov.in and icar.org.in and verified (see `Verified_Sources.xlsx`).
- The 2016 question booklet and Part-I key scans came from an unofficial host (helpBIOTECH/Google Drive) and are marked Unverified / HISTORICAL REFERENCE.
- The AgriDots 2016 PDF is a third-party reconstruction (classification D) and is excluded from all counts.
- All notes, practice questions, mock tests, plans, trackers and reports are original AI-assisted material — not official, may contain errors; verify doubtful points against standard textbooks.
- "90%+" is an aspirational practice target, not an official cut-off and not a guarantee of selection.
- No recurring monitoring automation exists; check asrb.gov.in manually.

## License

Research and preparation material assembled for personal study. Official ASRB/ICAR documents remain the property of their publishers. Do not redistribute paid or copyrighted material. The original AI-generated content in this repository may be reused for personal study.