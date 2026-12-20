# 11 - Trackers and Dashboard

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
