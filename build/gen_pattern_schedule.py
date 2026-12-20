# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from docgen import render_md
from data_official import *
from content_pattern import *

def W(rel, text):
    p = os.path.join(REPO, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(text)

sub = 'Official notification dated 11.11.2026 and syllabus OM dated 28.09.2026 | Analysis prepared 20 December 2026 | Not an official ASRB publication'
render_md(pattern_common_md('T3'), os.path.join(REPO, '04_EXAM_PATTERN_AND_MARKING/T3/T3_Exam_Pattern_And_Marking_Scheme.pdf'), os.path.join(REPO, '04_EXAM_PATTERN_AND_MARKING/T3/T3_Exam_Pattern_And_Marking_Scheme.md'), subtitle=sub)
render_md(pattern_common_md('T4'), os.path.join(REPO, '04_EXAM_PATTERN_AND_MARKING/T4/T4_Exam_Pattern_And_Marking_Scheme.pdf'), os.path.join(REPO, '04_EXAM_PATTERN_AND_MARKING/T4/T4_Exam_Pattern_And_Marking_Scheme.md'), subtitle=sub)
render_md(comparison_md(), os.path.join(REPO, '04_EXAM_PATTERN_AND_MARKING/Comparison/T3_vs_T4_Exam_Comparison.pdf'), os.path.join(REPO, '04_EXAM_PATTERN_AND_MARKING/Comparison/T3_vs_T4_Exam_Comparison.md'), subtitle=sub)
render_md(schedule_md(), os.path.join(REPO, '02_EXAM_DATES_AND_TIMINGS/ASRB_2026_Schedule_Status_T3_T4_2026-12-20.pdf'), os.path.join(REPO, '02_EXAM_DATES_AND_TIMINGS/ASRB_2026_Schedule_Status_T3_T4_2026-12-20.md'), subtitle='T-3 and T-4 schedule, date and timing status register | Last checked 20 December 2026 | Not an official ASRB publication')
render_md(exam_day_md(), os.path.join(REPO, '02_EXAM_DATES_AND_TIMINGS/Exam_Day_Instructions/ASRB_2026_Exam_Day_Instructions_From_Notification.pdf'), os.path.join(REPO, '02_EXAM_DATES_AND_TIMINGS/Exam_Day_Instructions/ASRB_2026_Exam_Day_Instructions_From_Notification.md'), subtitle='Extracted from the official notification dated 11.11.2026 | Admit card not yet released (20 December 2026)')

# ---------------- README files (explanatory, text) ----------------
W('01_OFFICIAL_NOTIFICATIONS/T3_Notification/README.md', '''# T-3 Notification folder

No separate T-3-only notification was issued. Technical Assistant (T-3) in ICAR Institutes is recruited through the combined notification:

`../Combined_Notification/ASRB_2026_Notification_2026-11-11.pdf` (F. No. 2(2)/2025-Exam dated 11.11.2026).

- T-3 vacancies (tentative): 1,254 (Annexure-VII, pages 21-22).
- T-3 Pay Level 5 (Rs. 29,200 - 92,300).
- This folder is intentionally left without a duplicate copy to avoid two "different" T-3 notifications. See README.md in the repository root for the evidence trail.
''')
W('01_OFFICIAL_NOTIFICATIONS/T4_Notification/README.md', '''# T-4 Notification folder

No separate T-4-only notification was issued. Senior Technical Assistant (T-4) in KVKs of ICAR is recruited through the combined notification:

`../Combined_Notification/ASRB_2026_Notification_2026-11-11.pdf` (F. No. 2(2)/2025-Exam dated 11.11.2026).

- T-4 vacancies (tentative): 139 (Annexure-VII, pages 21-22), in five functional groups only (A, B, C, D, J).
- T-4 Pay Level 6 (Rs. 35,400 - 1,12,400).
- This folder is intentionally left without a duplicate copy to avoid two "different" T-4 notifications.
''')
W('01_OFFICIAL_NOTIFICATIONS/Corrigendum/README.md', '''# Corrigendum

**No corrigendum to the notification dated 11.11.2026 was issued as on 20 December 2026** (ASRB website checked 20.12.2026).

Two subsequent official notices exist and are preserved under `../Recruitment_Updates/` instead of being labelled corrigenda:

| Date | Reference | Document | Effect |
|---|---|---|---|
| 17.12.2026 | F. No. 2(2)/2025-Exam (Pt-II) | ASRB_2026_Notice_Application_Extension_2026-12-17.pdf | Last date of online form registration extended to 31.12.2026, 11:59 PM. Earlier date 17.12.2026 is retained in the original notification. |
| 18.12.2026 | F. No. 7(31)/2026-Exam | ASRB_2026_Notice_Fisheries_Eligibility_2026-12-18.pdf | Provisionally permits four additional degrees for the Fisheries Science functional group following the Kerala High Court order dated 16.12.2026 in WP(C) No. 43825/2026; rest of the notification unchanged. |

If a corrigendum is issued later, save it in this folder as `ASRB_2026_Corrigendum_<YYYY-MM-DD>.pdf` and record it in `12_SOURCE_REGISTER/Update_History.xlsx`; do not overwrite these files.
''')
W('01_OFFICIAL_NOTIFICATIONS/Recruitment_Updates/README.md', '''# Recruitment Updates (chronological)

| Date | Document | Status | Notes |
|---|---|---|---|
| 28.09.2026 | ICAR syllabus OM (saved under 03_OFFICIAL_SYLLABUS) | OFFICIALLY CONFIRMED | Scheme and syllabus notified for T-3 and T-4. |
| 11.11.2026 | Main notification F. No. 2(2)/2025-Exam (saved under ../Combined_Notification) | OFFICIALLY CONFIRMED | Application 18.11.2026 to 17.12.2026; Prelims Feb 2027 (tentative); Mains date TBA. |
| 18.11.2026 | Online application started | OFFICIALLY CONFIRMED (notification) | - |
| 17.12.2026 | Notice F. No. 2(2)/2025-Exam (Pt-II): ASRB_2026_Notice_Application_Extension_2026-12-17.pdf | OFFICIALLY CONFIRMED | Online registration extended to 31.12.2026, 11:59 PM. Fee payment/correction dates not expressly restated. |
| 18.12.2026 | Notice F. No. 7(31)/2026-Exam: ASRB_2026_Notice_Fisheries_Eligibility_2026-12-18.pdf | OFFICIALLY CONFIRMED | Provisional eligibility for B.Sc. Aquaculture, B.Sc. Zoology, B.Sc. Industrial Fisheries, B.Sc. Zoology - Model 2 Aquaculture under Fisheries Science group, subject to Kerala HC WP(C) 43825/2026. |
| 20.12.2026 | Repository research cut-off | Last checked | No exam-date, admit-card, city-intimation, shift, answer-key or result notice for T-3/T-4 on asrb.gov.in. |

Earlier official documents are retained in their original form; nothing has been overwritten.
''')
W('02_EXAM_DATES_AND_TIMINGS/T3_Exam_Schedule/README.md', '''# T-3 Exam Schedule - status as on 20 December 2026

| Item | Status |
|---|---|
| Preliminary CBT (common Paper-I) | February 2027 - **TENTATIVE** (month only) |
| Exact Preliminary date | **NOT ANNOUNCED** |
| Preliminary reporting time / gate closing / shift / start / end | **NOT ANNOUNCED** |
| Mains CBT (Paper-II) date | **NOT ANNOUNCED** |
| Mains reporting time / gate closing / shift / start / end | **NOT ANNOUNCED** |
| Exam city allotment / city intimation | **NOT ANNOUNCED** |
| Admit card release date | **NOT ANNOUNCED** ("about one week prior") |

See `../ASRB_2026_Schedule_Status_T3_T4_2026-12-20.pdf` for the full status register and sources. T-3 and T-4 share the same Preliminary paper and the same schedule; no separate T-3 timing has been notified.
''')
W('02_EXAM_DATES_AND_TIMINGS/T4_Exam_Schedule/README.md', '''# T-4 Exam Schedule - status as on 20 December 2026

T-4 follows the **same combined examination schedule** as T-3. No separate T-4 date or timing has been notified.

| Item | Status |
|---|---|
| Preliminary CBT (common Paper-I) | February 2027 - **TENTATIVE** (month only) |
| Exact Preliminary date | **NOT ANNOUNCED** |
| Preliminary reporting time / gate closing / shift / start / end | **NOT ANNOUNCED** |
| Mains CBT (Paper-II) date | **NOT ANNOUNCED** |
| Mains reporting time / gate closing / shift / start / end | **NOT ANNOUNCED** |
| Exam city allotment / city intimation | **NOT ANNOUNCED** |
| Admit card release date | **NOT ANNOUNCED** ("about one week prior") |

See `../ASRB_2026_Schedule_Status_T3_T4_2026-12-20.pdf`.
''')
W('02_EXAM_DATES_AND_TIMINGS/Admit_Card/README.md', '''# Admit Card (Admission Certificate) - status as on 20 December 2026

- **Release date: NOT ANNOUNCED.**
- Notification (Important Note xii, page 4): Admission Certificates will be made downloadable from https://www.asrb.gov.in only, **about one week prior to the date of examination**. No other form of communication will be used.
- Once released, download and save the T-3/T-4 admit card here as `ASRB_2026_T3_Admit_Card_<ExamDate>.pdf` or `ASRB_2026_T4_Admit_Card_<ExamDate>.pdf`; check name, roll number, registration number, centre, shift, reporting time and photo/signature.
- The admit card is the authoritative source for reporting time, gate closing time and shift. Nothing is assumed here.
''')
print('pattern/schedule/readmes done')
