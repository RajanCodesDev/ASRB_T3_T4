# -*- coding: utf-8 -*-
"""Validate the repository, write root README + inventory + Validation_Report, then (optionally) zip."""
import os, sys, io, csv, hashlib, zipfile, datetime
sys.path.insert(0, os.path.dirname(__file__))
from data_official import REPO, ROOT, SOURCES
import pymupdf
from openpyxl import load_workbook

problems = []
warnings = []

def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

# ---------------------------------------------------------------- collect files
files = []
for root, dirs, fns in os.walk(REPO):
    dirs.sort()
    for fn in sorted(fns):
        files.append(os.path.join(root, fn))
rels = [os.path.relpath(p, REPO).replace(os.sep, '/') for p in files]

# ---------------------------------------------------------------- checks
pdfs = [p for p in files if p.lower().endswith('.pdf')]
xlsxs = [p for p in files if p.lower().endswith('.xlsx')]
pdf_info = []
for p in pdfs:
    rel = os.path.relpath(p, REPO).replace(os.sep, '/')
    size = os.path.getsize(p)
    with open(p, 'rb') as f:
        head = f.read(5)
    if size == 0:
        problems.append('ZERO-BYTE PDF: ' + rel); continue
    if head[:4] != b'%PDF':
        problems.append('NOT A PDF (bad header %r): %s' % (head, rel)); continue
    try:
        d = pymupdf.open(p)
        pages = d.page_count
        txt = ''.join((d[i].get_text() or '') for i in range(min(pages, 4)))
        d.close()
    except Exception as e:
        problems.append('PDF OPEN FAILED: %s (%s)' % (rel, e)); continue
    if pages < 1:
        problems.append('PDF HAS ZERO PAGES: ' + rel)
    if len(txt.strip()) < 40 and 'Evidence' not in rel:
        warnings.append('Low text on first pages (may be a scan): %s' % rel)
    pdf_info.append((rel, pages, size))

xl_info = []
EXPECT = {
 '11_TRACKERS_AND_DASHBOARD/ICAR_ASRB_2026_Exam_Performance_Tracker.xlsx': ['Daily Study Tracker', 'T-3 Syllabus Completion', 'T-4 Syllabus Completion', 'Preliminary Mock Tests', 'T-3 Mains Mock Tests', 'T-4 Mains Mock Tests', 'Weak Topics', 'PYQ Completion', 'Revision Tracker', 'Overall Performance Dashboard'],
 '12_SOURCE_REGISTER/Verified_Sources.xlsx': ['Verified Sources', 'Status Labels', 'Ambiguities', 'Verification Method'],
 '12_SOURCE_REGISTER/Download_Register.xlsx': ['Download Attempts', 'Downloaded Files', 'Generated Deliverables'],
 '12_SOURCE_REGISTER/Missing_Documents.xlsx': ['Missing Documents', 'What IS available'],
 '12_SOURCE_REGISTER/Update_History.xlsx': ['Update History', 'Monitoring Status'],
}
for p in xlsxs:
    rel = os.path.relpath(p, REPO).replace(os.sep, '/')
    try:
        wb = load_workbook(p, read_only=True, data_only=False)
        names = wb.sheetnames
        rows = {n: wb[n].max_row for n in names}
        wb.close()
    except Exception as e:
        problems.append('XLSX OPEN FAILED: %s (%s)' % (rel, e)); continue
    xl_info.append((rel, names, rows))
    if rel in EXPECT and names != EXPECT[rel]:
        problems.append('SHEET NAMES MISMATCH in %s: %r' % (rel, names))
for p in files:
    if os.path.getsize(p) == 0:
        problems.append('ZERO-BYTE FILE: ' + os.path.relpath(p, REPO))

# every Verified_Sources local path exists
wb = load_workbook(os.path.join(REPO, '12_SOURCE_REGISTER', 'Verified_Sources.xlsx'), read_only=True)
ws = wb['Verified Sources']
src_rows = list(ws.iter_rows(min_row=5, values_only=True))
for r in src_rows:
    if r[10] == 'Downloaded' and r[9] and not os.path.exists(os.path.join(REPO, r[9].replace('/', os.sep))):
        problems.append('VERIFIED_SOURCES path missing: %s' % r[9])
wb.close()

# Download_Register downloaded files: exist + sha matches
wb = load_workbook(os.path.join(REPO, '12_SOURCE_REGISTER', 'Download_Register.xlsx'), read_only=True)
ws = wb['Downloaded Files']
for r in ws.iter_rows(min_row=5, values_only=True):
    rel, sz, sha = r[3], r[4], r[7]
    fp = os.path.join(REPO, rel.replace('/', os.sep))
    if not os.path.exists(fp):
        problems.append('DOWNLOAD_REGISTER path missing: %s' % rel)
    elif os.path.getsize(fp) != sz:
        problems.append('DOWNLOAD_REGISTER size mismatch: %s' % rel)
    elif sha256(fp) != sha:
        problems.append('DOWNLOAD_REGISTER sha mismatch: %s' % rel)
ws2 = wb['Generated Deliverables']
inv_paths = set(r[0] for r in ws2.iter_rows(min_row=5, values_only=True))
wb.close()
missing_in_inv = [r for r in rels if r not in inv_paths]
if missing_in_inv:
    warnings.append('Files present but not yet in Generated Deliverables inventory (newer than last register build): %d' % len(missing_in_inv))

# Evidence path in Verified_Sources (SRC-07/SRC-08 use local under Evidence)
# expected folder structure
EXPECT_DIRS = ['01_OFFICIAL_NOTIFICATIONS', '02_EXAM_DATES_AND_TIMINGS', '03_OFFICIAL_SYLLABUS', '04_EXAM_PATTERN_AND_MARKING', '05_PREVIOUS_YEAR_QUESTION_PAPERS', '06_OFFICIAL_ANSWER_KEYS', '07_PYQ_ANALYSIS', '08_STUDY_MATERIAL', '09_PRACTICE_QUESTIONS', '10_30_DAY_STUDY_PLAN', '11_TRACKERS_AND_DASHBOARD', '12_SOURCE_REGISTER', '13_FINAL_REPORT', '14_PRELIMS_REVISION_DIGEST']
for d in EXPECT_DIRS:
    if not os.path.isdir(os.path.join(REPO, d)):
        problems.append('MISSING TOP FOLDER: ' + d)

# key deliverable files
MUST = ['11_TRACKERS_AND_DASHBOARD/Study_Tracker.xlsx', '11_TRACKERS_AND_DASHBOARD/Mock_Test_Tracker.xlsx', '11_TRACKERS_AND_DASHBOARD/Syllabus_Completion.xlsx', '11_TRACKERS_AND_DASHBOARD/PYQ_Tracker.xlsx',
        '12_SOURCE_REGISTER/Verified_Sources.xlsx', '12_SOURCE_REGISTER/Download_Register.xlsx', '12_SOURCE_REGISTER/Missing_Documents.xlsx', '12_SOURCE_REGISTER/Update_History.xlsx',
        '13_FINAL_REPORT/Complete_Exam_Guide.pdf', '13_FINAL_REPORT/T3_Exam_Guide.pdf', '13_FINAL_REPORT/T4_Exam_Guide.pdf', '13_FINAL_REPORT/Exam_Comparison.pdf', '13_FINAL_REPORT/Preparation_Roadmap.pdf', '13_FINAL_REPORT/Research_Gaps.pdf',
        '09_PRACTICE_QUESTIONS/Preliminary_MCQ/Prelims_Practice_MCQ_200_Questions_Original_AI.pdf', '10_30_DAY_STUDY_PLAN/30_Day_Study_Plan_Complete.pdf',
        '05_PREVIOUS_YEAR_QUESTION_PAPERS/Combined_Examinations/T3_2016_CCIITA_Question_Paper_Scan_UnofficialHost.pdf', '06_OFFICIAL_ANSWER_KEYS/T3/ASRB_Official_Answer_Key_2016_T3_PartI_Scan_UnofficialHost.pdf']
for m in MUST:
    if not os.path.exists(os.path.join(REPO, m.replace('/', os.sep))):
        problems.append('MISSING REQUIRED DELIVERABLE: ' + m)

# counts per top folder
counts = {}
for rel in rels:
    top = rel.split('/')[0]
    counts[top] = counts.get(top, 0) + 1
total_size = sum(os.path.getsize(p) for p in files)

# ---------------------------------------------------------------- inventory CSV
inv_csv = os.path.join(REPO, 'Repository_Inventory.csv')
with io.open(inv_csv, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f)
    w.writerow(['Relative_Path', 'Top_Folder', 'Type', 'Size_Bytes', 'SHA256'])
    for p, rel in zip(files, rels):
        w.writerow([rel, rel.split('/')[0], os.path.splitext(rel)[1].lower().lstrip('.'), os.path.getsize(p), sha256(p)])

# ---------------------------------------------------------------- validation report txt
L = []
L.append('VALIDATION REPORT - ICAR_ASRB_2026_COMPLETE_PREPARATION')
L.append('Generated: 20 December 2026 (research cut-off)')
L.append('')
L.append('SUMMARY')
L.append('  Total files: %d' % len(files))
L.append('  Total size: %.2f MB' % (total_size / 1048576.0))
L.append('  PDF files: %d (all opened with PyMuPDF: %s)' % (len(pdf_info), 'PASS' if not any('PDF' in x for x in problems) else 'FAIL'))
L.append('  XLSX workbooks: %d (all opened with openpyxl: %s)' % (len(xl_info), 'PASS' if not any('XLSX' in x for x in problems) else 'FAIL'))
L.append('  Zero-byte / non-PDF-masquerade issues: %d' % len([x for x in problems if 'ZERO-BYTE' in x or 'NOT A PDF' in x]))
L.append('  Problems: %d | Warnings: %d' % (len(problems), len(warnings)))
L.append('')
L.append('FILES PER TOP-LEVEL FOLDER')
for d in EXPECT_DIRS:
    L.append('  %-38s %d' % (d, counts.get(d, 0)))
L.append('  %-38s %d' % ('(root files)', counts.get('.', 0)))
L.append('')
L.append('XLSX WORKBOOKS AND SHEETS')
for rel, names, rows in xl_info:
    L.append('  %s' % rel)
    L.append('     sheets (%d): %s' % (len(names), '; '.join('%s[%d rows]' % (n, rows[n]) for n in names)))
L.append('')
L.append('PDF FILES (path | pages | bytes)')
for rel, pages, size in sorted(pdf_info):
    L.append('  OK  %-105s %3d pages  %9d bytes' % (rel, pages, size))
L.append('')
L.append('PROBLEMS')
if problems:
    for x in problems: L.append('  [FAIL] ' + x)
else:
    L.append('  None.')
L.append('')
L.append('WARNINGS / NOTES')
if warnings:
    for x in warnings: L.append('  [NOTE] ' + x)
else:
    L.append('  None.')
L.append('')
L.append('NOTES')
L.append('  - Low-text warnings are expected for scanned official notices (17.12.2026 extension notice, 2016 notice) and the historical 2016 scans.')
L.append('  - Source verification: official downloads from asrb.gov.in and icar.org.in; historical 2016 booklet/key scans from an unofficial host are marked Unverified and classification A-/B-equivalent; AgriDots is classification D.')
L.append('  - Every file in the repository is listed in Repository_Inventory.csv (relative path, size, SHA-256).')
with io.open(os.path.join(REPO, '13_FINAL_REPORT', 'Validation_Report.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(L) + '\n')

# ---------------------------------------------------------------- root README
readme = '''# ICAR-ASRB Centralized Combined Examination 2026 - Complete Preparation Repository (T-3 and T-4)

**Research cut-off / as-on date:** 20 December 2026
**Prepared for:** Technical Assistant (T-3) in ICAR Institutes **and** Senior Technical Assistant (T-4) in KVKs of ICAR
**Status of the exam:** application window extended to **31.12.2026, 11:59 PM**; Preliminary CBT **tentatively February 2027** (exact date NOT ANNOUNCED); Mains date NOT ANNOUNCED; admit card, city intimation and shift timings NOT ANNOUNCED.

> This is an offline, source-verified preparation repository. Official ASRB/ICAR documents are kept unchanged in their original folders. Everything created for study (notes, practice questions, mock tests, plans, trackers, reports) is **original AI-assisted material** and is labelled as such; it is **not** an official ASRB/ICAR publication, **not** a previous-year paper and **not** copied from coaching or paid material.

## 1. Quick start (what to open first)

| You want to... | Open |
|---|---|
| Understand the whole exam in 20 minutes | `13_FINAL_REPORT/Complete_Exam_Guide.pdf` |
| Read about your post | `13_FINAL_REPORT/T3_Exam_Guide.pdf` or `T4_Exam_Guide.pdf` |
| Compare T-3 and T-4 | `13_FINAL_REPORT/Exam_Comparison.pdf` |
| Start a study plan today | `10_30_DAY_STUDY_PLAN/30_Day_Study_Plan_Complete.pdf`, then `Daily_Timetable/30_Day_Daily_Timetable.pdf` |
| Practise Prelims questions | `09_PRACTICE_QUESTIONS/Preliminary_MCQ/Prelims_Practice_MCQ_200_Questions_Original_AI.pdf` |
| Sit a full-length Prelims mock | `09_PRACTICE_QUESTIONS/Mock_Tests/Prelims_Mock_Test_01_100Q_Original_AI.pdf` (and Mock 02) |
| Practise Mains questions for your group | `09_PRACTICE_QUESTIONS/T3_Mains_MCQ/` (T-3) or `T4_Mains_MCQ/` (T-4) |
| Track your preparation | `11_TRACKERS_AND_DASHBOARD/ICAR_ASRB_2026_Exam_Performance_Tracker.xlsx` |
| Check where a fact comes from | `12_SOURCE_REGISTER/Verified_Sources.xlsx` |
| See what is missing or not yet published | `12_SOURCE_REGISTER/Missing_Documents.xlsx` and `13_FINAL_REPORT/Research_Gaps.pdf` |
| Read the official documents | `01_OFFICIAL_NOTIFICATIONS/`, `03_OFFICIAL_SYLLABUS/` |

## 2. Key confirmed facts (as on 20 December 2026)

- **Notification:** F. No. 2(2)/2025-Exam dated **11.11.2026** - one combined notification for both posts. No separate T-3 or T-4 notification exists. **No corrigendum** was issued as on 20.12.2026.
- **Updates:** notice dated **17.12.2026** extended the last date of online application to **31.12.2026, 11:59 PM**; notice dated **18.12.2026** provisionally permits four additional degrees for the Fisheries Science group after a Kerala High Court order.
- **Syllabus:** ICAR OM dated **28.09.2026** - **common to T-3 and T-4**; English (35 pages) and Hindi (47 pages) PDFs saved.
- **Posts and vacancies (tentative):** T-3 Pay Level 5, **1,254 posts** in all ten groups A-J; T-4 Pay Level 6, **139 posts** in only five groups A, B, C, D, J. No T-4 vacancies in Civil, Agricultural, Electrical, Electronics & Instrumentation Engineering, or Library/Information/Documentation.
- **Prelims (Paper-I, common, qualifying only):** General Knowledge 25 + General English 25 + Quantitative Aptitude 25 + General Agriculture 25 = 100 questions, 60 minutes, **+1 / -0.25**, no rounding. Qualifying: UR 30%, EWS/OBC 25%, SC/ST/PwBD 20%. Shortlisting 1:15 of group vacancies, category-wise.
- **Mains (Paper-II, merit only):** 100 questions x 3 marks = **300 marks**, 120 minutes, **-1 per wrong answer**, syllabus of the chosen functional group. No interview; merit based on Mains aggregate only.
- **Age:** 21-30 years as on the closing date (relaxations as per rules). **Fee:** UR Rs. 300 for one post / Rs. 600 for both; EWS/OBC Rs. 150 / Rs. 300; SC/ST/PwBD/Women/Transgender/Ex-Servicemen NIL.
- **Unresolved:** fee-payment and correction-window dates after the 17.12.2026 extension were not restated - verify on asrb.gov.in / the application portal.
- **Not yet announced:** exact Prelims date, Mains date, admit card, city intimation, reporting/gate/shift timings, answer keys, results, cut-offs.
- **Contact:** t3t42026@asrb.gov.in; 011-25846166 / 25848172 (Extn. 314).

## 3. Status labels used everywhere

| Label | Meaning |
|---|---|
| OFFICIALLY CONFIRMED | Expressly stated in a downloaded, verified official ASRB/ICAR document |
| TENTATIVE | Officially indicated as approximate or subject to confirmation |
| NOT ANNOUNCED | Not published by ASRB/ICAR as on 20.12.2026 - never guessed here |
| HISTORICAL REFERENCE | Older material (2016 T-3 examination) kept for context only |

## 4. Folder map

| Folder | Files | What is inside |
|---|---:|---|
'''
DESCS = [
 ('01_OFFICIAL_NOTIFICATIONS', 'Official notification (two copies), the 17.12.2026 and 18.12.2026 notices, README notes on corrigendum and separate notifications'),
 ('02_EXAM_DATES_AND_TIMINGS', 'Schedule status of every date/timing item; exam-day instructions from the notification; admit-card and T-3/T-4 schedule status notes'),
 ('03_OFFICIAL_SYLLABUS', 'Official English/Hindi syllabus PDFs; T-3 and T-4 complete syllabus compilations; common Preliminary and functional-group compilations; cleaned and structured copies'),
 ('04_EXAM_PATTERN_AND_MARKING', 'Detailed T-3 and T-4 pattern and marking documents and the T-3 vs T-4 comparison'),
 ('05_PREVIOUS_YEAR_QUESTION_PAPERS', 'Historical 2016 T-3 booklet scan (unofficial host, A-equivalent), AgriDots third-party reconstruction (classification D, NOT official), 2016 ASRB notice; README notes for empty T-3/T-4 subfolders'),
 ('06_OFFICIAL_ANSWER_KEYS', 'Historical 2016 T-3 Part-I answer key scan (Q1-85, unofficial host, B-equivalent); no T-4 key exists'),
 ('07_PYQ_ANALYSIS', 'Analysis of the 2016 official-scan paper only: question map CSV, subject and topic frequency, repeated concepts, Top-100 priority topics, difficulty observations'),
 ('08_STUDY_MATERIAL', 'Original AI-assisted notes: General Knowledge, General English, Quantitative Aptitude, General Agriculture, T-3 technical (A-J), T-4 technical (A, B, C, D, J), revision notes'),
 ('09_PRACTICE_QUESTIONS', 'Original AI-generated practice: 200 Prelims MCQs, explanations, 2 full-length Prelims mocks, 105 T-3 Mains sectional questions (A-J), 55 T-4 Mains sectional questions (A, B, C, D, J)'),
 ('10_30_DAY_STUDY_PLAN', 'Master 30-day plan, printable daily timetable, daily checklist, T-3 and T-4 technical tracks, revision/error-analysis plan, exam-day strategy'),
 ('11_TRACKERS_AND_DASHBOARD', '10-sheet main performance tracker + Study_Tracker, Mock_Test_Tracker, Syllabus_Completion, PYQ_Tracker (live formulas, blank for your data)'),
 ('12_SOURCE_REGISTER', 'Verified_Sources, Download_Register, Missing_Documents, Update_History workbooks and Evidence snapshots'),
 ('13_FINAL_REPORT', 'Complete Exam Guide, T-3 Exam Guide, T-4 Exam Guide, Exam Comparison, Preparation Roadmap, Research Gaps, Validation Report'),
 ('14_PRELIMS_REVISION_DIGEST', 'Dated Prelims revision PDFs built from shared quiz results: error review + around-the-topic focus zones (Agriculture, GK, English, QA) + self-test + syllabus-linked GK/Agriculture reading with official source IDs; source JSON per date in source/; same-date updates appended at the end of that date PDF'),
]
for d, desc in DESCS:
    readme += '| `%s/` | %d | %s |\n' % (d, counts.get(d, 0), desc)
readme += '''| Root | 3 | `README.md`, `Repository_Inventory.csv`, `Validation_Report.txt` (inside 13) |

**Totals:** @@NFILES@@ files, @@SIZEMB@@ MB. Every file is listed with its SHA-256 in `Repository_Inventory.csv`.

## 5. What is original, what is official, what is historical

| Category | Files | Honesty note |
|---|---|---|
| Official ASRB/ICAR documents (2026) | Notification (2 copies), 2 notices, English and Hindi syllabus | Downloaded from asrb.gov.in / icar.org.in and verified; see SRC-01 to SRC-06, SRC-08 |
| Official historical documents (2016) | 02.06.2016 ASRB notice; CCIITA-2016 booklet scan; signed Part-I key scan | Historical reference only; the booklet and key scans came from an unofficial host and are marked Unverified (SRC-09, SRC-10, SRC-11) |
| Third-party reconstruction | AgriDots 2016 PDF | Classification D - different question set from the official scan; NOT an official PYQ; excluded from all counts (SRC-12) |
| Original AI-assisted study material | Notes, practice questions, mock tests, 30-day plans, reports | Written for this repository from the official syllabus/pattern; not official, may contain errors - verify doubtful points |
| Trackers and registers | 9 Excel workbooks | Blank, formula-driven; registers are filled from the actual files and sources |

## 6. What is missing (see `12_SOURCE_REGISTER/Missing_Documents.xlsx` for all 19 items)

- **Not yet announced:** exact Prelims date (only "February 2027" tentative), Mains date, reporting/gate-closing/shift timings, exam city intimation, admit-card release date, correction window after extension, fee-payment last date after extension (unresolved).
- **Not yet existing:** 2026 question papers, answer keys, results, cut-offs; official 2026 sample questions.
- **Not found:** any authentic T-4 previous-year paper (any year); T-3 papers other than 2016; official 2016 Part-II answer key (Q86-100); official-domain copies of the 2016 booklet/key/notice.
- **Not created:** automated monitoring. The Chrome browse extension was installed at the user's request but remained paired-offline, so research used direct HTTP and PyMuPDF. **No recurring check is active - check asrb.gov.in manually.**

## 7. Questions you may have

**Is this repo for T-3 or T-4?** Both. The Preliminary syllabus and paper are common; the Mains syllabus depends on the functional group, not the post. T-4 has only five groups.

**Are the 200 MCQs "PYQ-based top 200"?** No. They are original AI-generated practice mapped to the official syllabus. Only one historical official paper (2016, old scheme) exists, and its analysis is kept separately in `07_PYQ_ANALYSIS/`.

**Does 90%+ guarantee selection?** No. It is an aspirational practice target used in the plan; qualifying marks and merit are governed by the official rules, and cut-offs depend on competition and paper difficulty.

**How current is this?** Everything is "as on 20 December 2026". New notices should be added to the existing folders and registers (see `12_SOURCE_REGISTER/Update_History.xlsx`, sheet "Monitoring Status").

## 8. Archive

The whole repository is also packed as `ICAR_ASRB_2026_COMPLETE_PREPARATION.zip` next to this folder (the ZIP contains the folder `ICAR_ASRB_2026_COMPLETE_PREPARATION/`). Extract it anywhere and open `README.md`.
'''.replace('@@NFILES@@', str(len(files))).replace('@@SIZEMB@@', '%.2f' % (total_size / 1048576.0))
io.open(os.path.join(REPO, 'README.md'), 'w', encoding='utf-8', newline='\n').write(readme)

print('files', len(files), 'pdfs', len(pdf_info), 'xlsx', len(xl_info), 'problems', len(problems), 'warnings', len(warnings))
for x in problems: print('FAIL', x)
for x in warnings: print('NOTE', x)

# ---------------------------------------------------------------- zip (optional flag)
if '--zip' in sys.argv:
    zpath = os.path.join(ROOT, 'ICAR_ASRB_2026_COMPLETE_PREPARATION.zip')
    if os.path.exists(zpath): os.remove(zpath)
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for root, dirs, fns in os.walk(REPO):
            dirs.sort()
            for fn in sorted(fns):
                full = os.path.join(root, fn)
                arc = os.path.join('ICAR_ASRB_2026_COMPLETE_PREPARATION', os.path.relpath(full, REPO)).replace(os.sep, '/')
                z.write(full, arc)
    with zipfile.ZipFile(zpath) as z:
        bad = z.testzip()
        n = len(z.namelist())
    print('ZIP:', zpath, os.path.getsize(zpath), 'bytes;', n, 'entries; testzip:', bad)
