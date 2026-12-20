# -*- coding: utf-8 -*-
"""Generate Excel trackers (11_TRACKERS_AND_DASHBOARD) and source registers (12_SOURCE_REGISTER)."""
import os, sys, io, json, hashlib, shutil, datetime
sys.path.insert(0, os.path.dirname(__file__))
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.utils import get_column_letter
from data_official import *

T11 = os.path.join(REPO, '11_TRACKERS_AND_DASHBOARD')
T12 = os.path.join(REPO, '12_SOURCE_REGISTER')
os.makedirs(T11, exist_ok=True); os.makedirs(T12, exist_ok=True)
os.makedirs(os.path.join(T12, 'Evidence'), exist_ok=True)

NAVY = '12355B'; GREEN = '1F6F43'; LIGHT = 'EEF3F8'; AMBER = 'FFF4D6'; GREY = 'F1F4F7'; INPUT = 'FFFFFF'; CALC = 'EAF1E6'
thin = Side(style='thin', color='C9D3DE')
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
HFONT = Font(name='Calibri', bold=True, color='FFFFFF', size=10)
HFILL = PatternFill('solid', fgColor=NAVY)
TFONT = Font(name='Calibri', bold=True, color=NAVY, size=14)
NFONT = Font(name='Calibri', italic=True, color='5A6470', size=9)
CFONT = Font(name='Calibri', bold=True, color='1B1F24', size=10)
BFONT = Font(name='Calibri', size=10)
CALCFILL = PatternFill('solid', fgColor=CALC)
SUBFILL = PatternFill('solid', fgColor=LIGHT)
WARNFILL = PatternFill('solid', fgColor=AMBER)
WRAP = Alignment(wrap_text=True, vertical='top')
CENTER = Alignment(horizontal='center', vertical='center', wrap_text=True)

def title(ws, text, note, ncols):
    ws['A1'] = text; ws['A1'].font = TFONT
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=min(ncols, 10))
    ws['A2'] = note; ws['A2'].font = NFONT; ws['A2'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=min(ncols, 10))
    ws.row_dimensions[1].height = 22; ws.row_dimensions[2].height = 42

def header(ws, row, cols, widths, height=30):
    for i, c in enumerate(cols, start=1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = HFONT; cell.fill = HFILL; cell.alignment = CENTER; cell.border = BORDER
        ws.column_dimensions[get_column_letter(i)].width = widths[i - 1]
    ws.row_dimensions[row].height = height
    ws.freeze_panes = ws.cell(row=row + 1, column=2)

def body(ws, r0, r1, ncols, calc_cols=(), fmt=None, center_cols=()):
    for r in range(r0, r1 + 1):
        for c in range(1, ncols + 1):
            cell = ws.cell(row=r, column=c)
            cell.font = BFONT; cell.border = BORDER
            cell.alignment = CENTER if c in center_cols else WRAP
            if c in calc_cols:
                cell.fill = CALCFILL
            if fmt and c in fmt:
                cell.number_format = fmt[c]

def add_dv(ws, formula1, cell_range, prompt=None):
    dv = DataValidation(type='list', formula1='"%s"' % formula1, allow_blank=True, showDropDown=False)
    dv.error = 'Choose a value from the list'; dv.errorTitle = 'Invalid entry'
    if prompt:
        dv.prompt = prompt; dv.promptTitle = 'Pick from list'
    ws.add_data_validation(dv); dv.add(cell_range)

def section_row(ws, row, text, ncols=3):
    c = ws.cell(row=row, column=1, value=text); c.font = CFONT; c.fill = SUBFILL
    for k in range(2, ncols + 1):
        ws.cell(row=row, column=k).fill = SUBFILL
    return row + 1

# =====================================================================  sheet builders
def build_daily(ws):
    title(ws, 'DAILY STUDY TRACKER - ICAR-ASRB Centralized Combined Examination 2026 (T-3 & T-4)',
          'White cells: enter your data. Green cells: automatic formulas. Marks: Prelims = Correct - 0.25 x Incorrect; Mains = 3 x Correct - 1 x Incorrect (one-third of 3 marks per wrong answer, i.e. 1 mark; see the negative-marking note in 04_EXAM_PATTERN_AND_MARKING). Unattempted = Attempted - Correct - Incorrect. 300 entry rows; add rows by copying the last row formulas if needed.', 16)
    cols = ['Date', 'Day No (1-30)', 'Paper Type', 'Subject / Functional Group', 'Topic / Block', 'Study Hours', 'Questions Attempted', 'Correct', 'Incorrect', 'Unattempted (auto)', 'Accuracy (auto)', 'Marks (auto)', 'Time Taken (min)', 'Weakness / Error notes', 'Next Revision Date', 'Revised? (Yes/No)']
    widths = [12, 8, 11, 24, 30, 9, 11, 9, 9, 11, 10, 11, 10, 36, 13, 10]
    header(ws, 4, cols, widths, 34)
    r0, r1 = 5, 304
    body(ws, r0, r1, 16, calc_cols=(10, 11, 12), fmt={1: 'DD-MM-YYYY', 15: 'DD-MM-YYYY', 11: '0.0%', 12: '0.00'}, center_cols=(1, 2, 3, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16))
    for r in range(r0, r1 + 1):
        ws.cell(row=r, column=10, value='=IF(G%d="","",G%d-H%d-I%d)' % (r, r, r, r))
        ws.cell(row=r, column=11, value='=IF(OR(G%d="",G%d=0),"",H%d/G%d)' % (r, r, r, r))
        ws.cell(row=r, column=12, value='=IF(OR(G%d="",G%d=0),"",IF(C%d="Mains",3*H%d-I%d,H%d-0.25*I%d))' % (r, r, r, r, r, r, r))
    add_dv(ws, 'Prelims,Mains', 'C5:C304', 'Prelims = +1/-0.25; Mains = 3 marks/-1')
    add_dv(ws, 'Yes,No', 'P16:P304')
    ws.auto_filter.ref = 'A4:P304'

def syllabus_rows(groups):
    d = json.load(io.open(os.path.join(ROOT, '_research', 'syllabus_clean.json'), encoding='utf-8'))
    rows = []
    for g in d['groups']:
        if g['code'] not in groups:
            continue
        pages = g.get('pages', [])
        ref = 'Syllabus OM 28.09.2026, Annexure-II, Group %s%s' % (g['code'], (' (pp. %d-%d of official English PDF)' % (min(pages), max(pages))) if pages else '')
        k = 0
        for p in g.get('pre', []):
            k += 1
            rows.append((g['code'], g['name'], 'Preliminary block %d' % k, p.get('text', '').strip(), ref + ' - preliminary paragraph (before numbered units)'))
        for u in g.get('units', []):
            k += 1
            txt = (u.get('text') or '').strip()
            label = 'Unit %d' % k
            rows.append((g['code'], g['name'], label, txt, ref))
    return rows

def build_syllabus(ws, groups, post):
    title(ws, '%s SYLLABUS COMPLETION TRACKER (official syllabus OM dated 28.09.2026)' % post,
          'Status list: Not started / In progress / Revised / Mastered. Rows follow the topic blocks (preliminary paragraphs and numbered units) of the official English syllabus as extracted in the cleaned searchable copy; unit numbers in the source OCR were partly displaced, so blocks are numbered sequentially here. %s The official PDF (03_OFFICIAL_SYLLABUS) is authoritative - check each row against it. Confidence: 1 = seen once, 5 = can answer any MCQ without revision.' % ('T-4 has vacancies only in groups A, B, C, D and J (139 posts).' if post == 'T-4' else 'T-3 has vacancies in all ten groups A-J (1,254 posts).'), 11)
    cols = ['Group', 'Group Name', 'Unit / Topic Block', 'Syllabus topic (opening text of the block from the cleaned syllabus - verify in the official PDF)', 'Official syllabus reference', 'Status', 'Confidence (1-5)', 'First studied on', 'Last revised on', 'Next revision date', 'Notes']
    widths = [7, 30, 16, 80, 36, 13, 10, 12, 12, 12, 28]
    header(ws, 4, cols, widths, 34)
    rows = syllabus_rows(groups)
    r0 = 5; r1 = r0 + len(rows) - 1
    for i, (code, name, label, txt, ref) in enumerate(rows):
        r = r0 + i
        ws.cell(row=r, column=1, value=code); ws.cell(row=r, column=2, value=name); ws.cell(row=r, column=3, value=label)
        ws.cell(row=r, column=4, value=txt); ws.cell(row=r, column=5, value=ref); ws.cell(row=r, column=6, value='Not started')
    body(ws, r0, r1, 11, fmt={8: 'DD-MM-YYYY', 9: 'DD-MM-YYYY', 10: 'DD-MM-YYYY'}, center_cols=(1, 3, 6, 7, 8, 9, 10))
    for r in range(r0, r1 + 1):
        ws.cell(row=r, column=6).fill = PatternFill('solid', fgColor=INPUT)
    add_dv(ws, 'Not started,In progress,Revised,Mastered', 'F%d:F%d' % (r0, r1))
    add_dv(ws, '1,2,3,4,5', 'G%d:G%d' % (r0, r1))
    ws.auto_filter.ref = 'A4:K%d' % r1
    return r0, r1, len(rows)

def build_prelims_mocks(ws):
    title(ws, 'PRELIMINARY MOCK TESTS - Paper-I (100 Q, 60 min, +1 correct, -0.25 wrong)',
          'Enter section-wise Correct and Wrong counts; only the columns of the sections you attempted need values (leave the rest blank or 0). Total Attempted, Correct, Wrong, Unattempted, Score, Max Marks, Accuracy and Gap are automatic. Score = Total Correct - 0.25 x Total Wrong. The prefilled rows are the AI-generated practice tests of this repository; insert your own mock/coaching test rows as needed (do not call coaching tests official PYQs). Target 90+ is a practice target, not a guarantee.', 23)
    cols = ['Mock / Test', 'Date', 'Type', 'Total Questions', 'GK Correct', 'GK Wrong', 'English Correct', 'English Wrong', 'QA Correct', 'QA Wrong', 'Agriculture Correct', 'Agriculture Wrong', 'Total Attempted (auto)', 'Total Correct (auto)', 'Total Wrong (auto)', 'Unattempted (auto)', 'Score (auto)', 'Max Marks (auto)', 'Accuracy (auto)', 'Time Taken (min)', 'Weak topics', 'Target score', 'Gap to target (auto)']
    widths = [34, 11, 22, 9, 7, 7, 8, 8, 7, 7, 10, 10, 11, 11, 11, 11, 10, 10, 10, 10, 30, 10, 10]
    header(ws, 4, cols, widths, 38)
    pre = [('Prelims Mock 01 (AI practice, 100 Q)', 'Full 100 Q', 100), ('Prelims Mock 02 (AI practice, 100 Q)', 'Full 100 Q', 100),
           ('Sectional Set A - General Knowledge (25 Q)', 'Sectional 25 Q', 25), ('Sectional Set A - General English (25 Q)', 'Sectional 25 Q', 25),
           ('Sectional Set B - Quantitative Aptitude (25 Q)', 'Sectional 25 Q', 25), ('Sectional Set B - General Agriculture (25 Q)', 'Sectional 25 Q', 25)]
    r0, r1 = 5, 34
    for i, (name, typ, tq) in enumerate(pre):
        r = r0 + i
        ws.cell(row=r, column=1, value=name); ws.cell(row=r, column=3, value=typ); ws.cell(row=r, column=4, value=tq); ws.cell(row=r, column=22, value=90 if tq == 100 else 22.5)
    body(ws, r0, r1, 23, calc_cols=(13, 14, 15, 16, 17, 18, 19, 23), fmt={2: 'DD-MM-YYYY', 17: '0.00', 19: '0.0%', 22: '0.0', 23: '0.00'}, center_cols=tuple(range(2, 21)) + (22, 23))
    for r in range(r0, r1 + 1):
        ws.cell(row=r, column=13, value='=IF(COUNT(E{r}:L{r})=0,"",SUM(E{r}:L{r}))'.format(r=r))
        ws.cell(row=r, column=14, value='=IF(COUNT(E{r}:L{r})=0,"",N(E{r})+N(G{r})+N(I{r})+N(K{r}))'.format(r=r))
        ws.cell(row=r, column=15, value='=IF(COUNT(E{r}:L{r})=0,"",N(F{r})+N(H{r})+N(J{r})+N(L{r}))'.format(r=r))
        ws.cell(row=r, column=16, value='=IF(OR(D{r}="",M{r}=""),"",D{r}-M{r})'.format(r=r))
        ws.cell(row=r, column=17, value='=IF(OR(D{r}="",M{r}=""),"",N{r}-0.25*O{r})'.format(r=r))
        ws.cell(row=r, column=18, value='=IF(D{r}="","",D{r})'.format(r=r))
        ws.cell(row=r, column=19, value='=IF(OR(M{r}="",M{r}=0),"",N{r}/M{r})'.format(r=r))
        ws.cell(row=r, column=23, value='=IF(OR(Q{r}="",V{r}=""),"",V{r}-Q{r})'.format(r=r))
    add_dv(ws, 'Full 100 Q,Sectional 25 Q,Other', 'C5:C34')
    ws.auto_filter.ref = 'A4:W34'

def build_mains_mocks(ws, post, groups):
    allowed = 'ABCDEFGHIJ' if post == 'T-3' else 'ABCDJ'
    title(ws, '%s MAINS MOCK TESTS - Paper-II (100 Q x 3 = 300 marks, 120 min, -1 per wrong answer)' % post,
          'Score = 3 x Correct - 1 x Wrong (one-third of the 3 marks per wrong answer = 1 mark; the notification wording "1/3 marks (i.e. 1 marks)" is noted in 04_EXAM_PATTERN_AND_MARKING). %s Enter Correct and Wrong; Unattempted = Total Questions - Correct - Wrong. The prefilled rows are the AI-generated sectional practice sets (10-15 Q) in 09_PRACTICE_QUESTIONS - they are not full-length mocks; use the blank rows for full-length or additional tests.' % ('T-4 groups: A, B, C, D and J only.' if post == 'T-4' else 'T-3 groups: A to J.'), 14)
    cols = ['Test / Mock', 'Group', 'Type', 'Date', 'Total Questions', 'Correct', 'Wrong', 'Unattempted (auto)', 'Score (auto)', 'Max Marks (auto)', 'Accuracy (auto)', 'Time Taken (min)', 'Weak blocks / topics', 'Notes']
    widths = [38, 8, 16, 11, 10, 9, 9, 11, 10, 11, 10, 10, 34, 26]
    header(ws, 4, cols, widths, 36)
    r0, r1 = 5, 44
    qn = {'A': 15, 'B': 10, 'C': 10, 'D': 10, 'E': 10, 'F': 10, 'G': 10, 'H': 10, 'I': 10, 'J': 10}
    k = r0
    for g in groups:
        ws.cell(row=k, column=1, value='%s Group %s sectional practice set (AI, %d Q)' % (post, g, qn[g])); ws.cell(row=k, column=2, value=g); ws.cell(row=k, column=3, value='Sectional'); ws.cell(row=k, column=5, value=qn[g]); k += 1
        ws.cell(row=k, column=1, value='%s Group %s sectional re-attempt after revision' % (post, g)); ws.cell(row=k, column=2, value=g); ws.cell(row=k, column=3, value='Sectional'); ws.cell(row=k, column=5, value=qn[g]); k += 1
    body(ws, r0, r1, 14, calc_cols=(8, 9, 10, 11), fmt={4: 'DD-MM-YYYY', 9: '0.00', 11: '0.0%'}, center_cols=(2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12))
    for r in range(r0, r1 + 1):
        ws.cell(row=r, column=8, value='=IF(OR(E{r}="",F{r}="",G{r}=""),"",E{r}-F{r}-G{r})'.format(r=r))
        ws.cell(row=r, column=9, value='=IF(OR(E{r}="",F{r}="",G{r}=""),"",3*F{r}-G{r})'.format(r=r))
        ws.cell(row=r, column=10, value='=IF(E{r}="","",3*E{r})'.format(r=r))
        ws.cell(row=r, column=11, value='=IF(OR(F{r}="",G{r}="",F{r}+G{r}=0),"",F{r}/(F{r}+G{r}))'.format(r=r))
    add_dv(ws, allowed, 'B5:B44')
    add_dv(ws, 'Sectional,Full 100 Q', 'C5:C44')
    ws.auto_filter.ref = 'A4:N44'

def build_weak(ws):
    title(ws, 'WEAK TOPICS AND ERROR LOG',
          'One row per mistake or weak concept. Causes: Concept gap / Misread question / Silly calculation / Guess gone wrong / Time pressure / Fact not revised. A topic is Closed only after two consecutive correct fresh attempts (change Status to Closed manually). Values in the Status, Result, Cause and Priority columns are picked from drop-down lists.', 12)
    cols = ['Date added', 'Paper', 'Subject / Functional Group', 'Topic', 'Source (mock / practice set / notes)', 'Error cause', 'What went wrong', 'Correct concept / formula in one line', 'Re-test date', 'Re-test result', 'Status', 'Priority']
    widths = [11, 10, 24, 28, 22, 18, 30, 36, 11, 12, 10, 9]
    header(ws, 4, cols, widths, 32)
    r0, r1 = 5, 154
    body(ws, r0, r1, 12, fmt={1: 'DD-MM-YYYY', 9: 'DD-MM-YYYY'}, center_cols=(1, 2, 6, 9, 10, 11, 12))
    for r in range(r0, r1 + 1):
        ws.cell(row=r, column=10, value='Pending'); ws.cell(row=r, column=11, value='Open'); ws.cell(row=r, column=12, value='Medium')
    add_dv(ws, 'Prelims,Mains', 'B5:B154')
    add_dv(ws, 'Concept gap,Misread question,Silly calculation,Guess gone wrong,Time pressure,Fact not revised', 'F5:F154')
    add_dv(ws, 'Pending,Correct,Wrong', 'J5:J154')
    add_dv(ws, 'Open,Closed', 'K5:K154')
    add_dv(ws, 'High,Medium,Low', 'L5:L154')
    ws.auto_filter.ref = 'A4:L154'

PYQ_ITEMS = [
 ('2016 official booklet scan (unofficial host) - Part I, Section A General Knowledge', 2016, 'Official historical paper scan (A-equivalent) - NOT 2026', 'Part I Q1-20', 20, 'Key in official Part-I key scan; Q10 = B+D (both options correct)'),
 ('2016 official booklet scan - Part I, Section B General English', 2016, 'Official historical paper scan (A-equivalent) - NOT 2026', 'Part I Q21-40', 20, 'English questions printed in the Hindi section pages of the booklet'),
 ('2016 official booklet scan - Part I, Section C Mathematics', 2016, 'Official historical paper scan (A-equivalent) - NOT 2026', 'Part I Q41-60', 20, 'Official key available'),
 ('2016 official booklet scan - Part I, Section D Agriculture', 2016, 'Official historical paper scan (A-equivalent) - NOT 2026', 'Part I Q61-85', 25, 'Official key available'),
 ('2016 official booklet scan - Part II Code 01 Agriculture', 2016, 'Official historical paper scan (A-equivalent) - NOT 2026', 'Part II Q86-100 (Code 01)', 15, 'Answer key NOT in the collected official key extract; verify from textbook'),
 ('2016 official booklet scan - Part II Code 02 Library Science', 2016, 'Official historical paper scan (A-equivalent) - NOT 2026', 'Part II Q86-100 (Code 02)', 15, 'Alternative optional group; key not in collected extract'),
 ('2016 official booklet scan - Part II Code 03 Engineering/Workshop', 2016, 'Official historical paper scan (A-equivalent) - NOT 2026', 'Part II Q86-100 (Code 03)', 15, 'Alternative optional group; key not in collected extract'),
 ('AgriDots 2016 reconstruction (third party) - 130 questions', 2016, 'Third-party reconstruction D - NOT official', 'GK 20, English 20, QA 20, Gen Ag 40, Lib Sci 15, Engg 15', 130, 'Different question set from the official scan; own key and explanations; NOT counted as official PYQ'),
 ('Prelims original AI practice bank (50 x 4 sections)', 'Practice', 'AI original practice - NOT PYQ', 'GK 50, English 50, QA 50, Agriculture 50', 200, '09_PRACTICE_QUESTIONS/Preliminary_MCQ'),
 ('Prelims Mock Test 01 (AI)', 'Practice', 'AI original practice - NOT PYQ', '100 Q full-length', 100, '09_PRACTICE_QUESTIONS/Mock_Tests'),
 ('Prelims Mock Test 02 (AI)', 'Practice', 'AI original practice - NOT PYQ', '100 Q full-length', 100, '09_PRACTICE_QUESTIONS/Mock_Tests'),
 ('T-3 Mains sectional practice sets (AI)', 'Practice', 'AI original practice - NOT PYQ', 'Groups A-J', 105, '09_PRACTICE_QUESTIONS/T3_Mains_MCQ'),
 ('T-4 Mains sectional practice sets (AI)', 'Practice', 'AI original practice - NOT PYQ', 'Groups A, B, C, D, J', 55, '09_PRACTICE_QUESTIONS/T4_Mains_MCQ'),
 ('2026 Preliminary / Mains question papers', 2026, 'NOT YET EXISTING', 'Prelims and Mains', 0, 'Examination not yet held (Prelims tentatively February 2027). No 2026 PYQ exists.'),
]

def build_pyq(ws):
    title(ws, 'PYQ AND PRACTICE COMPLETION TRACKER',
          'No 2026 previous-year paper exists (the exam has not been held). The only official historical paper is the scanned 2016 T-3 booklet (old single-paper scheme); the AgriDots PDF is a third-party reconstruction of a different question set (classification D) and is NOT an official PYQ. Everything else listed is AI-original practice, clearly labelled. Enter Attempted, Correct and Wrong; Accuracy is automatic.', 12)
    cols = ['Item', 'Year', 'Classification', 'Part / Group', 'Questions in item', 'Attempted', 'Correct', 'Wrong', 'Accuracy (auto)', 'Attempted on', 'Review done? (Yes/No)', 'Notes']
    widths = [46, 8, 34, 30, 10, 10, 9, 9, 10, 12, 11, 44]
    header(ws, 4, cols, widths, 34)
    r0 = 5; r1 = r0 + len(PYQ_ITEMS) + 11
    for i, (item, yr, cls, part, qn, note) in enumerate(PYQ_ITEMS):
        r = r0 + i
        ws.cell(row=r, column=1, value=item); ws.cell(row=r, column=2, value=yr); ws.cell(row=r, column=3, value=cls)
        ws.cell(row=r, column=4, value=part); ws.cell(row=r, column=5, value=qn); ws.cell(row=r, column=12, value=note)
    body(ws, r0, r1, 12, calc_cols=(9,), fmt={10: 'DD-MM-YYYY', 9: '0.0%'}, center_cols=(2, 5, 6, 7, 8, 9, 10, 11))
    for r in range(r0, r1 + 1):
        ws.cell(row=r, column=9, value='=IF(OR(F{r}="",F{r}=0),"",G{r}/F{r})'.format(r=r))
    add_dv(ws, 'Yes,No', 'K5:K%d' % r1)
    ws.auto_filter.ref = 'A4:L%d' % r1
    return r0, r1

def build_revision(ws):
    title(ws, 'REVISION TRACKER - spaced revision cycle (R0 same day, R1 D+1, R2 D+3, R3 D+7, R4 D+15, R5 D+25/28)',
          'Enter the date on which each revision pass was actually completed in columns E-J (leave future passes blank). Revisions completed = count of dates. Status: Not due / Due / Done / Overdue (pick from list). Confidence 1-5. Revise each block at least 4 times before the exam; the last pass should be in Days 27-30.', 15)
    cols = ['Topic / Block', 'Subject / Paper', 'Group', 'First studied on', 'R0 (same day)', 'R1 (D+1)', 'R2 (D+3)', 'R3 (D+7)', 'R4 (D+15)', 'R5 (D+25/28)', 'Revisions completed (auto)', 'Confidence (1-5)', 'Status', 'Next revision date', 'Notes']
    widths = [34, 20, 8, 12, 12, 12, 12, 12, 12, 12, 11, 10, 11, 12, 30]
    header(ws, 4, cols, widths, 34)
    r0, r1 = 5, 124
    body(ws, r0, r1, 15, calc_cols=(11,), fmt={4: 'DD-MM-YYYY', 5: 'DD-MM-YYYY', 6: 'DD-MM-YYYY', 7: 'DD-MM-YYYY', 8: 'DD-MM-YYYY', 9: 'DD-MM-YYYY', 10: 'DD-MM-YYYY', 14: 'DD-MM-YYYY'}, center_cols=(3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14))
    for r in range(r0, r1 + 1):
        ws.cell(row=r, column=11, value='=COUNT(E{r}:J{r})'.format(r=r))
        ws.cell(row=r, column=13, value='Not due')
    add_dv(ws, '1,2,3,4,5', 'L5:L124')
    add_dv(ws, 'Not due,Due,Done,Overdue', 'M5:M124')
    ws.auto_filter.ref = 'A4:O124'

def build_dashboard(ws, t3r, t4r, pyqr):
    ws.column_dimensions['A'].width = 52; ws.column_dimensions['B'].width = 18; ws.column_dimensions['C'].width = 70
    title(ws, 'OVERALL PERFORMANCE DASHBOARD - ICAR-ASRB 2026 (T-3 & T-4)',
          'Every value on this sheet is an automatic formula reading the other nine sheets. Nothing here is pre-filled with fake data; values show blank or 0 until you log entries. Target 90%+ is an aspirational practice target, not a guarantee of score, rank or selection.', 3)
    r = 4

    def put(label, f, numfmt, note):
        nonlocal r
        ws.cell(row=r, column=1, value=label).font = BFONT
        c = ws.cell(row=r, column=2, value=f); c.number_format = numfmt; c.fill = CALCFILL; c.font = BFONT; c.border = BORDER
        ws.cell(row=r, column=1).border = BORDER
        ws.cell(row=r, column=3, value=note).font = NFONT
        r += 1

    D = "'Daily Study Tracker'"
    r = section_row(ws, r, 'A. STUDY LOG (from "Daily Study Tracker")')
    a0 = r
    put('Total study hours logged', '=SUM(%s!F5:F304)' % D, '0.0', 'Sum of Study Hours column')
    put('Number of days with a logged entry', '=COUNT(%s!F5:F304)' % D, '0', 'Rows where Study Hours is numeric')
    put('Average study hours per logged day', '=IF(B%d=0,"",B%d/B%d)' % (a0 + 1, a0, a0 + 1), '0.0', 'Total hours / logged days')
    put('Total questions attempted in study log', '=SUM(%s!G5:G304)' % D, '0', 'Includes both Prelims and Mains practice')
    put('Total correct (study log)', '=SUM(%s!H5:H304)' % D, '0', '')
    put('Total incorrect (study log)', '=SUM(%s!I5:I304)' % D, '0', '')
    put('Overall accuracy (study log)', '=IF(B%d=0,"",B%d/B%d)' % (a0 + 3, a0 + 4, a0 + 3), '0.0%', 'Total correct / total attempted')
    put('Total marks (study log, mixed papers)', '=SUM(%s!L5:L304)' % D, '0.00', 'Prelims rows scored -0.25 per wrong; Mains rows scored -1 per wrong')
    r += 1

    r = section_row(ws, r, 'B. PRELIMINARY MOCKS AND SECTIONAL TESTS (from "Preliminary Mock Tests")')
    P = "'Preliminary Mock Tests'"
    a0 = r
    put('Tests logged', '=COUNT(%s!Q5:Q34)' % P, '0', 'Rows with a computed score')
    put('Best Prelims score (out of 100 for full mocks)', '=IF(B%d=0,"",MAX(%s!Q5:Q34))' % (a0, P), '0.00', 'Sectional 25-Q sets have a maximum of 25')
    put('Average Prelims score', '=IF(B%d=0,"",AVERAGE(%s!Q5:Q34))' % (a0, P), '0.00', 'Sectional sets lower this average until full mocks dominate')
    put('Last Prelims score', '=IF(B%d=0,"",LOOKUP(9.99E+307,%s!Q5:Q34))' % (a0, P), '0.00', 'Most recent numeric score')
    put('Average accuracy on attempted', '=IF(B%d=0,"",AVERAGE(%s!S5:S34))' % (a0, P), '0.0%', '')
    put('Gap between average score and 90 target (full mocks)', '=IF(B%d=0,"",90-B%d)' % (a0, a0 + 2), '0.00', 'Negative = below target; only meaningful for 100-Q full mocks')
    put('Qualifying marks (UR / EWS-OBC / SC-ST-PwBD)', '30% / 25% / 20%', '@', 'Official notification dated 11.11.2026; Prelims is qualifying only')
    r += 1

    r = section_row(ws, r, 'C. T-3 MAINS MOCKS / SECTIONAL TESTS (from "T-3 Mains Mock Tests")')
    M3 = "'T-3 Mains Mock Tests'"
    a0 = r
    put('T-3 Mains tests logged', '=COUNT(%s!I5:I44)' % M3, '0', '')
    put('T-3 Mains average score', '=IF(B%d=0,"",AVERAGE(%s!I5:I44))' % (a0, M3), '0.00', 'Includes sectional sets (max 30-45 marks) until full 300-mark mocks are logged')
    put('T-3 Mains best score', '=IF(B%d=0,"",MAX(%s!I5:I44))' % (a0, M3), '0.00', '')
    put('T-3 Mains average accuracy', '=IF(B%d=0,"",AVERAGE(%s!K5:K44))' % (a0, M3), '0.0%', '')
    r += 1

    r = section_row(ws, r, 'D. T-4 MAINS MOCKS / SECTIONAL TESTS (from "T-4 Mains Mock Tests")')
    M4 = "'T-4 Mains Mock Tests'"
    a0 = r
    put('T-4 Mains tests logged', '=COUNT(%s!I5:I44)' % M4, '0', '')
    put('T-4 Mains average score', '=IF(B%d=0,"",AVERAGE(%s!I5:I44))' % (a0, M4), '0.00', '')
    put('T-4 Mains best score', '=IF(B%d=0,"",MAX(%s!I5:I44))' % (a0, M4), '0.00', '')
    put('T-4 Mains average accuracy', '=IF(B%d=0,"",AVERAGE(%s!K5:K44))' % (a0, M4), '0.0%', '')
    r += 1

    r = section_row(ws, r, 'E. WEAK TOPICS (from "Weak Topics")')
    W = "'Weak Topics'"
    put('Open weak topics', '=COUNTIF(%s!K5:K154,"Open")' % W, '0', '')
    put('Closed weak topics', '=COUNTIF(%s!K5:K154,"Closed")' % W, '0', 'Closed only after two consecutive correct fresh attempts')
    put('High-priority open topics', '=COUNTIFS(%s!K5:K154,"Open",%s!L5:L154,"High")' % (W, W), '0', '')
    r += 1

    r = section_row(ws, r, 'F. SYLLABUS COMPLETION (from "T-3 Syllabus Completion" and "T-4 Syllabus Completion")')
    S3 = "'T-3 Syllabus Completion'"; S4 = "'T-4 Syllabus Completion'"
    a0 = r
    put('T-3 tracked syllabus blocks', '=COUNTA(%s!F5:F200)' % S3, '0', 'All 10 groups; blocks from the official syllabus')
    put('T-3 blocks revised or mastered (coverage)', '=COUNTIF(%s!F5:F200,"Revised")+COUNTIF(%s!F5:F200,"Mastered")' % (S3, S3), '0', '')
    put('T-3 coverage %', '=IF(B%d=0,"",B%d/B%d)' % (a0, a0 + 1, a0), '0.0%', '')
    put('T-3 blocks mastered', '=COUNTIF(%s!F5:F200,"Mastered")' % S3, '0', '')
    put('T-3 mastery %', '=IF(B%d=0,"",B%d/B%d)' % (a0, a0 + 3, a0), '0.0%', 'T-3 sheet covers all 10 groups (A-J), including groups that T-4 applicants cannot choose')
    put('T-4 tracked syllabus blocks', '=COUNTA(%s!F5:F200)' % S4, '0', 'Groups A, B, C, D, J only')
    put('T-4 blocks revised or mastered (coverage)', '=COUNTIF(%s!F5:F200,"Revised")+COUNTIF(%s!F5:F200,"Mastered")' % (S4, S4), '0', '')
    put('T-4 coverage %', '=IF(B%d=0,"",B%d/B%d)' % (a0 + 5, a0 + 6, a0 + 5), '0.0%', '')
    put('T-4 blocks mastered', '=COUNTIF(%s!F5:F200,"Mastered")' % S4, '0', '')
    put('T-4 mastery %', '=IF(B%d=0,"",B%d/B%d)' % (a0 + 5, a0 + 8, a0 + 5), '0.0%', '')
    r += 1

    r = section_row(ws, r, 'G. PYQ / PRACTICE COMPLETION (from "PYQ Completion")')
    PQ = "'PYQ Completion'"
    a0 = r
    put('Total questions listed in PYQ & practice log', '=SUM(%s!E5:E%d)' % (PQ, pyqr), '0', 'Includes historical 2016 items and AI practice items')
    put('Questions attempted', '=SUM(%s!F5:F%d)' % (PQ, pyqr), '0', '')
    put('Completion %', '=IF(B%d=0,"",B%d/B%d)' % (a0, a0 + 1, a0), '0.0%', '')
    put('Accuracy on attempted PYQ/practice questions', '=IF(B%d=0,"",SUM(%s!G5:G%d)/B%d)' % (a0 + 1, PQ, pyqr, a0 + 1), '0.0%', '')
    r += 1

    r = section_row(ws, r, 'H. REVISION (from "Revision Tracker")')
    R = "'Revision Tracker'"
    put('Revision items tracked', '=COUNTA(%s!A5:A124)' % R, '0', '')
    put('Total revision passes completed', '=SUM(%s!K5:K124)' % R, '0', 'Each block should have at least 4 passes')
    put('Items marked Done', '=COUNTIF(%s!M5:M124,"Done")' % R, '0', '')
    put('Items overdue', '=COUNTIF(%s!M5:M124,"Overdue")' % R, '0', '')
    r += 1

    r = section_row(ws, r, 'I. RULES AND REMINDERS (official facts and honest caveats)')
    notes = [
     'Prelims (Paper-I): 100 Q, 60 min, +1/-0.25, qualifying only. Score = Correct - 0.25 x Wrong. Qualifying: UR 30%, EWS/OBC 25%, SC/ST/PwBD 20%.',
     'Mains (Paper-II): 100 Q x 3 marks = 300, 120 min, -1 per wrong answer. Score = 3 x Correct - 1 x Wrong. Merit is based on Mains aggregate only; Prelims marks are used only for tie-breaking.',
     'Mains negative-marking wording: notification says "1/3 marks (i.e. 1 marks)"; syllabus OM says "1 mark i.e 0.33%o per wrong answer". One-third of 3 marks = 1 mark, which is used in these formulas. Follow any ASRB clarification.',
     'Target 90%+ (Prelims 90+/100; Mains 270+/300) is an aspirational practice target. No score, rank or selection is guaranteed.',
     'Exam dates: Prelims tentatively February 2027 (exact date NOT ANNOUNCED); Mains date NOT ANNOUNCED. Reporting time, shifts, city intimation and admit card NOT ANNOUNCED as on 20 December 2026.',
     'Never enter invented data in this workbook. Blank dashboards are honest; filled dashboards with fake numbers are not.',
    ]
    for t in notes:
        ws.cell(row=r, column=1, value=t).font = BFONT
        ws.cell(row=r, column=1).alignment = Alignment(wrap_text=True, vertical='top')
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
        ws.row_dimensions[r].height = 30
        r += 1

# =====================================================================  main 10-sheet workbook
def new_wb():
    wb = Workbook(); wb.remove(wb.active); return wb

wb = new_wb()
ws = wb.create_sheet('Daily Study Tracker'); build_daily(ws)
ws = wb.create_sheet('T-3 Syllabus Completion'); t3r = build_syllabus(ws, list('ABCDEFGHIJ'), 'T-3')
ws = wb.create_sheet('T-4 Syllabus Completion'); t4r = build_syllabus(ws, ['A', 'B', 'C', 'D', 'J'], 'T-4')
ws = wb.create_sheet('Preliminary Mock Tests'); build_prelims_mocks(ws)
ws = wb.create_sheet('T-3 Mains Mock Tests'); build_mains_mocks(ws, 'T-3', list('ABCDEFGHIJ'))
ws = wb.create_sheet('T-4 Mains Mock Tests'); build_mains_mocks(ws, 'T-4', ['A', 'B', 'C', 'D', 'J'])
ws = wb.create_sheet('Weak Topics'); build_weak(ws)
ws = wb.create_sheet('PYQ Completion'); pyqr = build_pyq(ws)[1]
ws = wb.create_sheet('Revision Tracker'); build_revision(ws)
ws = wb.create_sheet('Overall Performance Dashboard'); build_dashboard(ws, t3r, t4r, pyqr)
wb.properties.title = 'ICAR-ASRB 2026 Exam Performance Tracker (T-3 & T-4)'
wb.properties.creator = 'ICAR-ASRB 2026 offline preparation repository'
wb.save(os.path.join(T11, 'ICAR_ASRB_2026_Exam_Performance_Tracker.xlsx'))
print('main workbook sheets:', wb.sheetnames, '| T-3 rows', t3r, '| T-4 rows', t4r)

# =====================================================================  Study_Tracker.xlsx
wb = new_wb()
ws = wb.create_sheet('Daily Study Log'); build_daily(ws)
ws = wb.create_sheet('Phase Summary')
title(ws, 'PHASE / WEEK SUMMARY (automatic from "Daily Study Log")', 'Sums are calculated from the Day No column (B) of the Daily Study Log: Week 1 = Days 1-7, Week 2 = Days 8-14, Week 3 = Days 15-21, Week 4 = Days 22-26, Week 5 = Days 27-30. Log the Day No (1-30) for every entry.', 7)
cols = ['Phase', 'Days', 'Study Hours', 'Questions Attempted', 'Correct', 'Accuracy', 'Marks (mixed Prelims/Mains formula)']
for i, c in enumerate(cols, 1):
    cell = ws.cell(row=4, column=i, value=c); cell.font = HFONT; cell.fill = HFILL; cell.alignment = CENTER; cell.border = BORDER
    ws.column_dimensions[get_column_letter(i)].width = [26, 10, 12, 13, 11, 11, 16][i - 1]
ws.row_dimensions[4].height = 30
phases = [('Phase 1 (Days 1-7)', 1, 7), ('Phase 2 (Days 8-14)', 8, 14), ('Phase 3 (Days 15-21)', 15, 21), ('Phase 4 (Days 22-26)', 22, 26), ('Phase 5 (Days 27-30)', 27, 30)]
D = '\'Daily Study Log\''
for i, (name, a, b) in enumerate(phases):
    r = 5 + i
    ws.cell(row=r, column=1, value=name); ws.cell(row=r, column=2, value='%d-%d' % (a, b))
    ws.cell(row=r, column=3, value='=SUMIFS(%s!F5:F304,%s!B5:B304,">=%d",%s!B5:B304,"<=%d")' % (D, D, a, D, b)).number_format = '0.0'
    ws.cell(row=r, column=4, value='=SUMIFS(%s!G5:G304,%s!B5:B304,">=%d",%s!B5:B304,"<=%d")' % (D, D, a, D, b))
    ws.cell(row=r, column=5, value='=SUMIFS(%s!H5:H304,%s!B5:B304,">=%d",%s!B5:B304,"<=%d")' % (D, D, a, D, b))
    ws.cell(row=r, column=6, value='=IF(D%d=0,"",E%d/D%d)' % (r, r, r)).number_format = '0.0%'
    ws.cell(row=r, column=7, value='=SUMIFS(%s!L5:L304,%s!B5:B304,">=%d",%s!B5:B304,"<=%d")' % (D, D, a, D, b)).number_format = '0.00'
    for c in range(1, 8):
        ws.cell(row=r, column=c).border = BORDER; ws.cell(row=r, column=c).font = BFONT
        if c >= 3:
            ws.cell(row=r, column=c).fill = CALCFILL; ws.cell(row=r, column=c).alignment = CENTER
r = 11
ws.cell(row=r, column=1, value='TOTAL').font = CFONT
ws.cell(row=r, column=3, value='=SUM(C5:C9)').number_format = '0.0'
ws.cell(row=r, column=4, value='=SUM(D5:D9)'); ws.cell(row=r, column=5, value='=SUM(E5:E9)')
ws.cell(row=r, column=6, value='=IF(D11=0,"",E11/D11)').number_format = '0.0%'
ws.cell(row=r, column=7, value='=SUM(G5:G9)').number_format = '0.00'
for c in range(1, 8):
    ws.cell(row=r, column=c).border = BORDER; ws.cell(row=r, column=c).fill = SUBFILL; ws.cell(row=r, column=c).alignment = CENTER
ws.cell(row=13, column=1, value='Tip: use the "Paper Type" column (Prelims / Mains) so that the Marks column applies -0.25 for Prelims and -1 for Mains rows.').font = NFONT
wb.properties.title = 'Study_Tracker'
wb.save(os.path.join(T11, 'Study_Tracker.xlsx'))

# =====================================================================  Mock_Test_Tracker.xlsx
wb = new_wb()
ws = wb.create_sheet('Prelims Mocks'); build_prelims_mocks(ws)
ws = wb.create_sheet('T-3 Mains Mocks'); build_mains_mocks(ws, 'T-3', list('ABCDEFGHIJ'))
ws = wb.create_sheet('T-4 Mains Mocks'); build_mains_mocks(ws, 'T-4', ['A', 'B', 'C', 'D', 'J'])
ws = wb.create_sheet('Score Dashboard')
ws.column_dimensions['A'].width = 50; ws.column_dimensions['B'].width = 16; ws.column_dimensions['C'].width = 64
title(ws, 'MOCK TEST SCORE DASHBOARD (automatic)', 'Prelims score = Correct - 0.25 x Wrong. Mains score = 3 x Correct - 1 x Wrong. All values are formulas from the three mock sheets. Target 90%+ is an aspirational practice target, not a guarantee.', 3)
r = 4
for block, sheet, col, rows in [('PRELIMS (out of 100 for full mocks)', '\'Prelims Mocks\'', 'Q', '5:34'), ('T-3 MAINS (out of 300 for full mocks; sectional sets are out of 30-45)', '\'T-3 Mains Mocks\'', 'I', '5:44'), ('T-4 MAINS (out of 300 for full mocks; sectional sets are out of 30-45)', '\'T-4 Mains Mocks\'', 'I', '5:44')]:
    r = section_row(ws, r, block)
    acc_col = 'S' if sheet == '\'Prelims Mocks\'' else 'K'
    for label, f, numfmt in [('Tests logged', '=COUNT(%s!%s%s)' % (sheet, col, rows), '0'),
                             ('Average score', '=IF(B%d=0,"",AVERAGE(%s!%s%s))' % (r, sheet, col, rows), '0.00'),
                             ('Best score', '=IF(B%d=0,"",MAX(%s!%s%s))' % (r, sheet, col, rows), '0.00'),
                             ('Average accuracy', '=IF(B%d=0,"",AVERAGE(%s!%s%s))' % (r, sheet, acc_col, rows), '0.0%')]:
        ws.cell(row=r, column=1, value=label).font = BFONT
        c = ws.cell(row=r, column=2, value=f); c.number_format = numfmt; c.fill = CALCFILL; c.font = BFONT
        ws.cell(row=r, column=1).border = BORDER; c.border = BORDER
        r += 1
    r += 1
wb.properties.title = 'Mock_Test_Tracker'
wb.save(os.path.join(T11, 'Mock_Test_Tracker.xlsx'))

# =====================================================================  Syllabus_Completion.xlsx
wb = new_wb()
ws = wb.create_sheet('T-3 Syllabus'); build_syllabus(ws, list('ABCDEFGHIJ'), 'T-3')
ws = wb.create_sheet('T-4 Syllabus'); build_syllabus(ws, ['A', 'B', 'C', 'D', 'J'], 'T-4')
ws = wb.create_sheet('Group Summary')
ws.column_dimensions['A'].width = 10; ws.column_dimensions['B'].width = 40
title(ws, 'GROUP-WISE SYLLABUS COMPLETION SUMMARY (automatic)', 'Counts read the Status column (F) of the T-3 Syllabus and T-4 Syllabus sheets. Coverage % = (Revised + Mastered) / total blocks. Mastery % = Mastered / total blocks.', 11)
hd = ['Group', 'Group Name', 'Total blocks', 'Not started', 'In progress', 'Revised', 'Mastered', 'Coverage % (Revised+Mastered)', 'Mastery %', 'T-3 vacancies', 'T-4 vacancies']
for i, c in enumerate(hd, 1):
    cell = ws.cell(row=4, column=i, value=c); cell.font = HFONT; cell.fill = HFILL; cell.alignment = CENTER; cell.border = BORDER
    ws.column_dimensions[get_column_letter(i)].width = [8, 36, 9, 10, 10, 9, 10, 14, 10, 10, 10][i - 1]
ws.row_dimensions[4].height = 36
d = json.load(io.open(os.path.join(ROOT, '_research', 'syllabus_clean.json'), encoding='utf-8'))
names = {g['code']: g['name'] for g in d['groups']}
for post, sheet, codes in (('T-3', '\'T-3 Syllabus\'', list('ABCDEFGHIJ')), ('T-4', '\'T-4 Syllabus\'', ['A', 'B', 'C', 'D', 'J'])):
    ws.cell(row=5, column=1, value=post + ' - groups').font = CFONT
for i, g in enumerate('ABCDEFGHIJ'):
    r = 6 + i
    ws.cell(row=r, column=1, value=g); ws.cell(row=r, column=2, value=names[g])
    t3 = '=COUNTIF(\'T-3 Syllabus\'!A5:A200,A%d)' % r
    ws.cell(row=r, column=3, value='=COUNTIF(\'T-3 Syllabus\'!A5:A200,A%d)+COUNTIF(\'T-4 Syllabus\'!A5:A200,A%d)' % (r, r))
    for j, st in enumerate(['Not started', 'In progress', 'Revised', 'Mastered']):
        ws.cell(row=r, column=4 + j, value='=COUNTIFS(\'T-3 Syllabus\'!A5:A200,$A%d,\'T-3 Syllabus\'!F5:F200,"%s")+COUNTIFS(\'T-4 Syllabus\'!A5:A200,$A%d,\'T-4 Syllabus\'!F5:F200,"%s")' % (r, st, r, st))
    ws.cell(row=r, column=8, value='=IF(C%d=0,"",(F%d+G%d)/C%d)' % (r, r, r, r)).number_format = '0.0%'
    ws.cell(row=r, column=9, value='=IF(C%d=0,"",G%d/C%d)' % (r, r, r)).number_format = '0.0%'
    ws.cell(row=r, column=10, value=dict((x[0], x[5]) for x in VAC)[g]); ws.cell(row=r, column=11, value=dict((x[0], x[12]) for x in VAC)[g])
    for c in range(1, 12):
        ws.cell(row=r, column=c).border = BORDER; ws.cell(row=r, column=c).font = BFONT; ws.cell(row=r, column=c).alignment = CENTER if c != 2 else WRAP
        if 3 <= c <= 9:
            ws.cell(row=r, column=c).fill = CALCFILL
ws.cell(row=17, column=1, value='Note: columns C-I sum the T-3 and T-4 sheets. For T-3 only, groups E-I appear once (T-3 only); for T-4, only groups A, B, C, D, J are tracked. Vacancy numbers are from Annexure-VII of the notification dated 11.11.2026.').font = NFONT
wb.properties.title = 'Syllabus_Completion'
wb.save(os.path.join(T11, 'Syllabus_Completion.xlsx'))

# =====================================================================  PYQ_Tracker.xlsx
wb = new_wb()
ws = wb.create_sheet('PYQ & Practice Log'); build_pyq(ws)
ws = wb.create_sheet('Paper Register')
title(ws, 'PAPER / PRACTICE REGISTER - what each item is and is NOT', 'This register mirrors the classification used in 05/06/07 and 12_SOURCE_REGISTER. No 2026 paper exists. The only official historical paper is the 2016 T-3 scan; the AgriDots PDF is a third-party reconstruction of a different question set and is NOT official. All other items are AI-original practice.', 9)
hd = ['Item', 'Year', 'Post', 'Classification (A-E)', 'Official?', 'Where saved', 'Key availability', 'Verification', 'Can it be called a PYQ?']
widths = [44, 8, 9, 34, 24, 58, 34, 34, 16]
for i, c in enumerate(hd, 1):
    cell = ws.cell(row=4, column=i, value=c); cell.font = HFONT; cell.fill = HFILL; cell.alignment = CENTER; cell.border = BORDER
    ws.column_dimensions[get_column_letter(i)].width = widths[i - 1]
ws.row_dimensions[4].height = 34
rows = [
 ('T3_2016_CCIITA_Question_Paper_Scan_UnofficialHost.pdf', 2016, 'T-3', 'A-equivalent: scan of official booklet, unofficial host', 'Original by ASRB; scan hosted by helpBIOTECH (Google Drive)', '05_PREVIOUS_YEAR_QUESTION_PAPERS/Combined_Examinations/', 'Part I Q1-85 official key scan in 06_OFFICIAL_ANSWER_KEYS/T3/; Part II key not in collected extract', 'Unverified unofficial host; booklet format and ASRB bilingual layout confirmed visually', 'Historical PYQ only (2016, old scheme); never as 2026 PYQ'),
 ('ASRB_Official_Answer_Key_2016_T3_PartI_Scan_UnofficialHost.pdf', 2016, 'T-3', 'B-equivalent: scan of signed official Part-I key, unofficial host', 'Original by ASRB; scan hosted by helpBIOTECH', '06_OFFICIAL_ANSWER_KEYS/T3/', 'Key itself (Q1-85, dated 02.08.2016, Q10 = B+D)', 'Unverified unofficial host; carries ASRB signature', 'Answer key (historical)'),
 ('T3_2016_Paper_Reconstruction_With_Key_AgriDots_ThirdParty.pdf', 2016, 'T-3', 'D: third-party reconstruction / practice paper', 'NO - AgriDots (third party)', '05_PREVIOUS_YEAR_QUESTION_PAPERS/Combined_Examinations/', 'Own key and explanations (not official)', 'Unverified; question set differs from official scan; explanations cite post-2016 events', 'NO - must not be called a PYQ'),
 ('ASRB_2016_Notice_T3_Common_Written_Exam_2016-06-02.pdf', 2016, 'T-3', 'Official historical notice', 'Yes - ASRB notice hosted by ICAR-CRIDA', '05_PREVIOUS_YEAR_QUESTION_PAPERS/Related_ICAR_Examinations/', 'Not applicable', 'Verified visual read (host TLS certificate expired; downloaded with -k)', 'Notice, not a question paper'),
 ('Prelims_Practice_MCQ_200_Questions_Original_AI.pdf', 'Practice', 'T-3 & T-4', 'AI original practice (not a PYQ category)', 'NO - AI-generated for this repository', '09_PRACTICE_QUESTIONS/Preliminary_MCQ/', 'In-built key and explanations', 'Original AI work; syllabus-mapped; verify doubtful answers', 'NO'),
 ('Prelims_Mock_Test_01/02_100Q_Original_AI.pdf', 'Practice', 'T-3 & T-4', 'AI original practice (mock)', 'NO - AI-generated', '09_PRACTICE_QUESTIONS/Mock_Tests/', 'In-built key and explanations', 'Original AI work', 'NO'),
 ('T3/T4 Mains sectional practice sets (AI)', 'Practice', 'T-3 / T-4', 'AI original practice (sectional)', 'NO - AI-generated', '09_PRACTICE_QUESTIONS/T3_Mains_MCQ/ and T4_Mains_MCQ/', 'In-built key and explanations', 'Original AI work; 10-15 Q per group, not full-length mocks', 'NO'),
 ('2026 Preliminary / Mains papers', 2026, 'T-3 & T-4', 'Not yet existing', 'Examination not yet held', '-', 'None', 'Prelims tentatively Feb 2027; Mains date not announced', 'NO - does not exist yet'),
]
r0 = 5
for i, row in enumerate(rows):
    for j, v in enumerate(row, 1):
        c = ws.cell(row=r0 + i, column=j, value=v); c.font = BFONT; c.border = BORDER; c.alignment = WRAP if j not in (2, 3) else CENTER
ws.freeze_panes = 'A5'; ws.auto_filter.ref = 'A4:I%d' % (r0 + len(rows) - 1)
wb.properties.title = 'PYQ_Tracker'
wb.save(os.path.join(T11, 'PYQ_Tracker.xlsx'))
print('trackers saved')
