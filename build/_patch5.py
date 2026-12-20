# -*- coding: utf-8 -*-
import io
p = 'build/gen_excels.py'
s = io.open(p, encoding='utf-8').read()

# fix tuple unpack in main
old = "ws = wb.create_sheet('PYQ Completion'); pyqr = build_pyq(ws)"
assert old in s
s = s.replace(old, "ws = wb.create_sheet('PYQ Completion'); pyqr = build_pyq(ws)[1]")

a = s.index("def build_dashboard(ws, t3r, t4r, pyqr):")
b = s.index("# =====================================================================  main 10-sheet workbook")
new = r'''def build_dashboard(ws, t3r, t4r, pyqr):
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

'''
s = s[:a] + new + s[b:]
io.open(p, 'w', encoding='utf-8').write(s)
print('patched')
