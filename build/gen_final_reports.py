# -*- coding: utf-8 -*-
"""Generate 13_FINAL_REPORT: six report PDFs (+ MD copies)."""
import os, sys, io
sys.path.insert(0, os.path.dirname(__file__))
from docgen import render_md
from data_official import *

P13 = os.path.join(REPO, '13_FINAL_REPORT')
os.makedirs(P13, exist_ok=True)
SUB = 'Research cut-off ' + RESEARCH_DATE_LONG + ' | Prepared from official ASRB/ICAR documents and clearly labelled AI-assisted material | Not an official ASRB/ICAR publication'

def R(md, base, title, subtitle=SUB):
    render_md(md, os.path.join(P13, base + '.pdf'), os.path.join(P13, base + '.md'), title=title, subtitle=subtitle)

def vac_table(with_cats=False):
    if not with_cats:
        md = '| Group | Functional area | T-3 vacancies | T-4 vacancies |\n|---|---|---:|---:|\n'
        for code, name, ur, obc, sc, st, ews, t3, t4ur, t4obc, t4sc, t4st, t4ews, t4 in VAC:
            md += '| %s | %s | %d | %s |\n' % (code, name, t3, (str(t4) if t4 else '0 (no T-4 post)'))
        md += '| **Total** |  | **%d** | **%d** |\n' % (VAC_T3_TOTAL, VAC_T4_TOTAL)
        return md
    md = '| Group | T-4 UR | T-4 OBC | T-4 SC | T-4 ST | T-4 EWS | T-4 Total | T-3 Total |\n|---|---:|---:|---:|---:|---:|---:|---:|\n'
    for code, name, ur, obc, sc, st, ews, t3, t4ur, t4obc, t4sc, t4st, t4ews, t4 in VAC:
        if t4:
            md += '| %s - %s | %d | %d | %d | %d | %d | **%d** | %d |\n' % (code, name, t4ur, t4obc, t4sc, t4st, t4ews, t4, t3)
    md += '| **Total** |  |  |  |  |  | **139** | **1,254** |\n'
    return md

GROUPS = {
 'A': ('Field/Farm Technician & Laboratory Technician (Agriculture)', 'Ecology; natural resources; agro-ecology; climate change; agroforestry; cropping systems; organic farming; weed science; soil science and fertility; INM; irrigation and water management; farm management and agricultural economics; extension; agricultural engineering; genetics and cell biology; plant breeding; seed technology; biotechnology; plant physiology and biochemistry; plant pathology; entomology; animal science and dairy; fisheries; horticulture; post-harvest technology.'),
 'B': ('Field/Farm Technician & Laboratory Technician (Animal Science)', 'Animal nutrition (energy partitioning, calorimetry, feed evaluation, TDN/DCP, ration formulation); animal physiology (blood, respiration, excretion, endocrinology, digestion, reproduction, lactation); genetics and breeding; animal health (viral, bacterial, parasitic diseases, vaccines, biosecurity); dairy science (milk composition, processing, products); meat science; poultry science; fishery science; extension and statistics.'),
 'C': ('Field/Farm Technician & Laboratory Technician (Fisheries Science)', 'Fish nutrition and feed technology; feeding management; fish physiology and biochemistry; fish genetics and biotechnology; fish pathology and health management; fish microbiology; aquaculture production systems; water quality; breeding and seed production; fisheries economics, extension and engineering; post-harvest technology.'),
 'D': ('Field/Farm Technician & Laboratory Technician (Social Science - Home Science / Community Science)', 'Foods and nutrition; human development; family resource management; textiles and apparel; home science extension and communication; community science and rural development.'),
 'E': ('Workshop Staff (Civil Engineering) - T-3 only', 'Building materials; concrete technology; building construction; strength of materials; structural analysis and design; surveying; soil mechanics and foundations; fluid mechanics and hydraulics; water supply and irrigation structures; environmental engineering; transportation engineering; construction management.'),
 'F': ('Workshop Staff (Agricultural Engineering) - T-3 only', 'Farm power, engines and tractors; tillage, sowing, planting, intercultivation, harvesting and threshing implements; sprayers and dusters; soil and water conservation engineering; irrigation and drainage; agricultural structures; food processing and post-harvest engineering; renewable energy; instrumentation and precision agriculture.'),
 'G': ('Workshop Staff (Electrical Engineering) - T-3 only', 'DC circuits and network theorems; AC fundamentals; three-phase systems; transformers; DC machines; induction and synchronous machines; power systems; measurements and instrumentation; power electronics; control systems; renewable energy; electrical installation and safety.'),
 'H': ('Workshop Staff (Electronics & Instrumentation Engineering) - T-3 only', 'Semiconductor devices and diodes; transistors and amplifiers; operational amplifiers; digital electronics and logic gates; microprocessors and microcontrollers; communication systems; sensors and transducers; measurement systems; signal conditioning; control systems; embedded systems; agricultural instrumentation and computing.'),
 'I': ('Library/Information Science/Documentation Staff - T-3 only', 'Foundations of library and information science; five laws; types of libraries; library management; classification (DDC, Colon, UDC); cataloguing (CCC, AACR2, RDA, MARC, OPAC); information sources and reference services; documentation and information retrieval; ICT and digital libraries; library automation and networking; research methods.'),
 'J': ('Information Technology', 'Computer fundamentals; number systems; data structures and algorithms; programming; operating systems; database management systems and SQL; computer networks and security; software engineering; web technologies; artificial intelligence/machine learning and data science; agricultural informatics and e-governance.'),
}

# =====================================================================  1. Complete Exam Guide
md = '''# Complete Examination Guide - ICAR-ASRB Centralized Combined Examination 2026 (T-3 and T-4)

> **Scope and honesty statement.** This guide consolidates the verified position as on **20 December 2026** from official ASRB/ICAR documents (notification dated 11.11.2026, notices dated 17.12.2026 and 18.12.2026, syllabus OM dated 28.09.2026) and clearly labelled AI-assisted preparation material created for this repository. It is not an official ASRB publication. Where a fact is not yet published, it is marked **NOT ANNOUNCED**; where it is officially provisional it is marked **TENTATIVE**; older material is marked **HISTORICAL REFERENCE**.

## 1. The examination at a glance

| Item | Position as on 20 December 2026 | Status |
|---|---|---|
| Examination | Centralized Combined Examination-2026 for Technical Assistant (T-3) in ICAR Institutes and Senior Technical Assistant (T-4) in KVKs of ICAR | OFFICIALLY CONFIRMED |
| Notification | F. No. 2(2)/2025-Exam dated 11.11.2026 (single combined notification; 34-page main copy and a 35-page home-page copy with cover are both saved) | OFFICIALLY CONFIRMED |
| Conducting body | Agricultural Scientists Recruitment Board (ASRB), ICAR, New Delhi | OFFICIALLY CONFIRMED |
| Syllabus | ICAR OM F. No. TS-19(6)/2024-Estt.IV (E-332924) dated 28.09.2026 - **common to T-3 and T-4** | OFFICIALLY CONFIRMED |
| Posts | T-3: Pay Level 5 (Rs. 29,200 - 92,300); T-4: Pay Level 6 (Rs. 35,400 - 1,12,400) of the 7th CPC Pay Matrix | OFFICIALLY CONFIRMED |
| Vacancies (tentative) | **T-3: 1,254** across Groups A-J; **T-4: 139** across Groups A, B, C, D, J; total 1,393 | OFFICIALLY CONFIRMED (numbers tentative per notification) |
| Online application | 18.11.2026 to **31.12.2026, 11:59 PM** (last date extended by notice dated 17.12.2026) | OFFICIALLY CONFIRMED |
| Fee-payment and correction-window dates after the extension | Not restated in the 17.12.2026 notice (originally fee 17.12.2026; correction 18-20.12.2026) | UNRESOLVED - check asrb.gov.in / application portal |
| Preliminary CBT (Paper-I) | **February 2027** (exact date to be announced in due course) | TENTATIVE |
| Mains CBT (Paper-II) | To be announced in due course | NOT ANNOUNCED |
| Admit card, city intimation, reporting/gate/shift timings | Not yet published | NOT ANNOUNCED |

## 2. Confirmed schedule and status of every key date

| Event | T-3 | T-4 | Status / source |
|---|---|---|---|
| Notification | 11.11.2026 | 11.11.2026 | OFFICIALLY CONFIRMED (F. No. 2(2)/2025-Exam) |
| Online application starts | 18.11.2026 | 18.11.2026 | OFFICIALLY CONFIRMED |
| Last date of online application | 31.12.2026, 11:59 PM | 31.12.2026, 11:59 PM | OFFICIALLY CONFIRMED (extended by notice dated 17.12.2026) |
| Last date of fee payment | Originally 17.12.2026; post-extension date not stated | Same | UNRESOLVED - verify on ASRB website |
| Correction window | Originally 18.12.2026-20.12.2026; not restated | Same | UNRESOLVED - verify on ASRB website |
| Preliminary CBT | February 2027 (tentative) | February 2027 (tentative) | TENTATIVE - exact date NOT ANNOUNCED |
| Mains CBT | To be notified | To be notified | NOT ANNOUNCED |
| Admit card | About one week before the exam (download from asrb.gov.in only) | Same | NOT ANNOUNCED |
| Answer keys (tentative, then final) | After the examination on asrb.gov.in | Same | NOT PUBLISHED |
| Result | After each stage | Same | NOT PUBLISHED |

The ASRB notice board was checked on 20.12.2026 (evidence saved in `12_SOURCE_REGISTER/Evidence/`). Besides the two December notices, no examination date, admit-card, city-intimation, shift-timing, answer-key, result or corrigendum item for the 2026 T-3/T-4 examination was displayed.

## 3. Two-stage selection process

1. **Stage 1 - Preliminary CBT (Paper-I), qualifying:** 100 questions, 100 marks, 60 minutes, +1 per correct and **-0.25 per wrong** answer, no rounding of fractional marks. Qualifying marks: UR 30%, EWS/OBC 25%, SC/ST/PwBD 20%. Candidates who qualify are shortlisted for the Mains in the ratio of **1:15 of the vacancies of each functional group, category-wise**, on the basis of Preliminary marks / normalized marks.
2. **Stage 2 - Mains CBT (Paper-II), merit-determining:** 100 questions x 3 marks = **300 marks**, 120 minutes, **-1 per wrong answer** (one-third of the 3 marks). Merit and selection are based on Mains performance only; **there is no interview**.
3. **Tie-breaking:** where aggregate marks (marks in the Mains examination) are equal, the notification prescribes (a) higher marks in the Preliminary examination, (b) higher marks in Section 3 (Quantitative Aptitude) of the Preliminary examination, and (c) candidate older in age; the notification also mentions alphabetical order as a further criterion.

## 4. Paper-I Preliminary - pattern

| Section | Subject | Questions | Marks | Correct | Wrong | Medium |
|---|---|---:|---:|---:|---:|---|
| 1 | General Knowledge | 25 | 25 | +1 | -0.25 | English and Hindi |
| 2 | General English | 25 | 25 | +1 | -0.25 | English |
| 3 | Quantitative Aptitude | 25 | 25 | +1 | -0.25 | English and Hindi |
| 4 | General Agriculture | 25 | 25 | +1 | -0.25 | English and Hindi |
| **Total** |  | **100** | **100** | **+1** | **-0.25** | CBT only |

- **Formula:** Score = Correct - 0.25 x Wrong (unattempted = 0). Example: 80 correct, 12 wrong, 8 unattempted -> 80 - 3 = 77/100.
- The same Paper-I is written by every candidate (T-3 only, T-4 only or both). It is a qualifying paper; its marks are used only for shortlisting and tie-breaking, not for the final merit list.
- Preliminary syllabus (from Annexure-II of the syllabus OM): **General Knowledge** - current events (national and international), history, geography, polity, economy, scientific discoveries and inventions, arts, culture, sports, governance, etc.; **General English** - grammar, vocabulary, comprehension, etc.; **Quantitative Aptitude** - arithmetic, algebra, geometry, trigonometry, statistics, data interpretation, etc.; **General Agriculture** - basics of agriculture and allied fields at general awareness level.

## 5. Paper-II Mains - pattern

| Item | Details |
|---|---|
| Papers | One paper (Paper-II) |
| Questions | 100 objective-type MCQs |
| Marks | 300 (3 marks per question) |
| Duration | 120 minutes |
| Syllabus | Functional-group specific (the group chosen in the application) |
| Per correct answer | +3 |
| Per wrong answer | **-1** (one-third of the 3 marks) |
| Unattempted | 0 |
| Maximum | 300 |

**Formula used throughout this repository:** Score = 3 x Correct - 1 x Wrong. Example: 93 correct, 4 wrong, 3 unattempted -> 279 - 4 = 275/300.

**Wording ambiguity to know.** The notification (Plan of Mains Examination) says *"1/3 marks (i.e. 1 marks) will be deducted for each wrong answer"*, while the syllabus OM says *"negative marking of 1 mark i.e 0.33%o per wrong answer"*. One-third of the 3 marks is 1 mark; that is the deduction applied in all trackers here. Follow any clarification issued by ASRB.

## 6. Vacancies by functional group

''' + vac_table() + '''
The T-4 vacancy numbers with category break-up are in the T-4 guide. T-4 has **no vacancies** in Groups E (Civil Engineering), F (Agricultural Engineering), G (Electrical Engineering), H (Electronics & Instrumentation Engineering) and I (Library/Information Science/Documentation Staff); those five groups are available for T-3 only. A candidate may apply for **one functional group only**, and if applying for both posts that single group must be one of A, B, C, D or J.

## 7. Eligibility in brief (always verify against Annexure-V and Annexure-VIII of the notification)

- **Nationality:** Indian citizen; also Nepal, Bhutan, Tibetan refugees who came to India before 01.01.1962, and persons of Indian origin who migrated from specified countries, subject to a Government of India eligibility certificate.
- **Age (as on the closing date of online application):** 21 to 30 years. Upper-age relaxation: SC/ST up to 5 years; OBC (Non-Creamy Layer) up to 3 years; PwBD up to 10 years (cumulative with SC/ST/OBC where applicable); Ex-Servicemen 3 years after deduction of military service, and other categories as per rules.
- **Educational qualification (common table for T-3 and T-4):** a relevant Bachelor's degree / three-year diploma / B.Tech/B.E. for the chosen group, for example B.Sc. Agriculture/Horticulture for Group A, B.V.Sc. & A.H. for Animal Science, B.F.Sc. for Fisheries Science, Bachelor's in Library Science for Group I, and BCA/B.Sc. Computer Science/IT or B.Tech/BE in IT/CS/ECE for Group J. For exact lists, including the subjects accepted under Group A and the engineering branches accepted under Group F, read Annexure-VIII in the official notification.
- **Fisheries Science (Group C) - provisional eligibility notice dated 18.12.2026:** in compliance with the Kerala High Court order dated 16.12.2026 in WP(C) No. 43825/2026, candidates with **B.Sc. Aquaculture, B.Sc. Zoology, B.Sc. Industrial Fisheries and B.Sc. Zoology (Model 2 Aquaculture)** are provisionally permitted to apply under the Fisheries Science functional group, subject to the outcome of the case. Fees are non-refundable.
- **Application fee:** UR Rs. 300 (T-3 only) / Rs. 300 (T-4 only) / Rs. 600 (both); EWS/OBC Rs. 150 / Rs. 150 / Rs. 300; SC/ST/PwBD/Women/Transgender/Ex-Servicemen: NIL. Transaction charges are borne by the candidate; the fee is non-refundable.

## 8. Functional groups and Mains syllabus scope

The Mains paper is set from the group chosen in the application. The syllabus is the same for T-3 and T-4 in the groups common to both.

| Group | Name | T-3 | T-4 | Scope of the Mains syllabus (summary; the official PDF is authoritative) |
|---|---|---|---|---|
'''
for g in 'ABCDEFGHIJ':
    code, name, ur, obc, sc, st, ews, t3, t4ur, t4obc, t4sc, t4st, t4ews, t4 = [v for v in VAC if v[0] == g][0]
    md += '| %s | %s | %d | %s | %s |\n' % (g, name, t3, (str(t4) if t4 else 'none'), GROUPS[g][1])
md += '''
## 9. Application process - practical checklist

1. **Read the notification first** (34 pages) and confirm your group eligibility against Annexure-VIII before paying any fee.
2. **Register on the online application portal** linked from asrb.gov.in; keep your registration number, password and the e-mail/mobile used safe.
3. **Choose the post(s) and ONE functional group.** T-3 only, T-4 only or both. A T-4-only applicant cannot choose Groups E-I.
4. **Upload documents:** recent photograph and signature as specified in the notification, and the category/PwBD/EWS certificates where applicable. Ensure the photo ID you upload is the one you will carry in original to the centre.
5. **Pay the fee** (if applicable) and check for a fresh notice if you are paying after 17.12.2026, because the extension notice restated only the application last date.
6. **Download and keep the confirmation page / application PDF.** Use the correction window if available and if restatement is issued.
7. **Track ASRB notices** for the exam date, admit card, city intimation and instructions. Use the manual tracking table in `12_SOURCE_REGISTER/Update_History.xlsx` ("Monitoring Status") - no automatic monitoring is active.

**Contact (from the notification):** e-mail t3t42026@asrb.gov.in; telephone 011-25846166 / 25848172 (Extn. 314), 09:30-17:00 on working days.

## 10. Exam-day essentials (from the notification; details such as reporting time will come with the admit card)

- Carry the **Admission Certificate (admit card)**, the **original photo identity card uploaded in the application** (Aadhaar / Voter ID / PAN / Passport / Driving Licence / any other State or Central Government photo ID), and **two passport-size coloured photographs**. Candidates without the original ID and photographs will not be allowed to sit the examination.
- Smart phones, pagers, smart devices and any other communication device or electronic gadget are strictly prohibited on the centre premises; infringement can lead to disqualification and debarment.
- PwBD candidates who need a scribe must apply to t3t42026@asrb.gov.in at least 10 days before the examination; compensatory time of 20 minutes per hour is admissible.
- Reach the centre by the reporting time printed on the admit card (NOT ANNOUNCED yet). The Board does not assure safe keeping of valuables.

## 11. After the examination

- ASRB places **tentative answer keys** on asrb.gov.in. Online representations are allowed on payment of **Rs. 50 per question** (non-refundable); representations by letter, e-mail or any other mode are not entertained. Final answer keys are used for result processing and uploaded after the result. There is no re-evaluation.
- Save the official question paper, keys and notices and update this repository's source registers.

## 12. What was true in 2016 - and why it does not describe 2026

| Item | 2016 T-3 examination (HISTORICAL REFERENCE) | 2026 examination |
|---|---|---|
| Scheme | Single 2-hour written examination (ASRB notice dated 02.06.2016; exam held 17.07.2016, 10:00-12:00, 52 ICAR institutes) | Two-stage CBT: Prelims + Mains |
| Paper structure | Part I: GK 20, General English 20, Mathematics 20, Agricultural Science 25; Part II optional group 15 (Code 01 Agriculture, Code 02 Library Science, Code 03 Engineering/Workshop, Code 04 Hindi) | Prelims: GK 25, English 25, Quant 25, General Agriculture 25; Mains: 100 group-specific questions |
| Evidence available | Scan of the official bilingual booklet and the signed Part-I key (Q1-85, dated 02.08.2016, Q10 = B+D), hosted unofficially; a third-party reconstruction (AgriDots) of a different question set | No paper, key or result exists yet |

Use the 2016 paper only as a diagnostic of historical difficulty and topic areas, never as a model of the 2026 pattern. See `07_PYQ_ANALYSIS/` and `05_PREVIOUS_YEAR_QUESTION_PAPERS/`.

## 13. How to use this repository

| Folder | Use it for |
|---|---|
| `01_OFFICIAL_NOTIFICATIONS` | The notification, the two December notices and README notes (no corrigendum exists) |
| `02_EXAM_DATES_AND_TIMINGS` | Current status of every date/timing item and exam-day instructions from the notification |
| `03_OFFICIAL_SYLLABUS` | Official English and Hindi syllabus PDFs, clean searchable/structured copies, T-3 and T-4 compilations |
| `04_EXAM_PATTERN_AND_MARKING` | Detailed pattern, marking, qualifying and T-3 vs T-4 comparison documents |
| `05_PREVIOUS_YEAR_QUESTION_PAPERS` / `06_OFFICIAL_ANSWER_KEYS` | Historical 2016 scan and key (clearly labelled) and third-party reconstruction (clearly NOT official) |
| `07_PYQ_ANALYSIS` | Topic frequency and priority analysis of the 2016 official-scan paper (HISTORICAL REFERENCE) |
| `08_STUDY_MATERIAL` | Original AI-assisted notes for Prelims subjects, T-3/T-4 technical notes and revision notes |
| `09_PRACTICE_QUESTIONS` | 200 original Prelims MCQs, 2 full-length Prelims mocks, T-3 and T-4 Mains sectional practice sets with keys and explanations (all AI-original, NOT PYQs) |
| `10_30_DAY_STUDY_PLAN` | 30-day plan, printable timetable, T-3/T-4 technical tracks, revision and exam-day strategy |
| `11_TRACKERS_AND_DASHBOARD` | Blank, formula-driven Excel trackers for daily study, syllabus, mocks, weak topics, PYQs, revision and dashboard |
| `12_SOURCE_REGISTER` | Verified sources, downloads with checksums, missing documents, update history, evidence snapshots |
| `13_FINAL_REPORT` | This guide, the T-3 and T-4 guides, comparison, roadmap and research-gaps report |

## 14. Honest limitations

- No 2026 previous-year paper, official mock test, answer key or cut-off exists; all practice questions here are **original AI-generated** and may contain errors - verify doubtful answers against standard textbooks.
- The "90%+" in the plan is an aspirational practice target, **not an official cut-off and not a guarantee** of score, rank or selection.
- No "top-200 MCQs based on previous-year evidence" is claimed: the only official historical evidence is one 2016 paper under an older scheme.
- No authentic T-4 previous-year paper was found.
- Dates, timings, admit card and city details must be checked on **asrb.gov.in**; nothing in this repository substitutes for the official admit card and notices.
'''
R(md, 'Complete_Exam_Guide', 'Complete Exam Guide - ICAR-ASRB 2026 (T-3 and T-4)')

# =====================================================================  2. T-3 Exam Guide
md = '''# T-3 Exam Guide - Technical Assistant in ICAR Institutes

> **Scope.** This guide is for the **Technical Assistant (T-3)** post in ICAR Institutes under the Centralized Combined Examination-2026. Verified position as on 20 December 2026 from the official notification (11.11.2026), notices (17.12.2026, 18.12.2026) and syllabus OM (28.09.2026). Not an official ASRB publication.

## 1. Post profile

| Item | Details | Status |
|---|---|---|
| Post | Technical Assistant (T-3) in ICAR Institutes (Field/Farm Technician & Laboratory Technician, Workshop Staff, Library/Information Science/Documentation Staff, Information Technology) | OFFICIALLY CONFIRMED |
| Employer | Indian Council of Agricultural Research (ICAR) institutes | OFFICIALLY CONFIRMED |
| Pay Level | Level 5 of the 7th CPC Pay Matrix (Rs. 29,200 - 92,300) | OFFICIALLY CONFIRMED |
| Vacancies | **1,254** (tentative) across all ten functional groups A-J | OFFICIALLY CONFIRMED (numbers tentative) |
| Functional groups | All ten: A-J | OFFICIALLY CONFIRMED |
| Selection | Preliminary CBT (qualifying, shortlisting 1:15 group-wise/category-wise) + Mains CBT (merit only); no interview | OFFICIALLY CONFIRMED |

## 2. T-3 vacancies by functional group

| Group | Functional group | T-3 vacancies |
|---|---|---:|
'''
for code, name, ur, obc, sc, st, ews, t3, t4ur, t4obc, t4sc, t4st, t4ews, t4 in VAC:
    md += '| %s | %s | %d |\n' % (code, name, t3)
md += '''| **Total** |  | **1,254** |

The largest T-3 groups are A - Agriculture (699), J - Information Technology (133) and B - Animal Science (115). Groups E to I exist for T-3 only. The full category-wise break-up is in `04_EXAM_PATTERN_AND_MARKING/T3/T3_Exam_Pattern_And_Marking_Scheme.pdf` and Annexure-VII of the notification.

## 3. T-3 eligibility (verify every detail in Annexure-V and Annexure-VIII of the notification)

- **Age:** 21 to 30 years as on the closing date of online application; relaxable for SC/ST (5 years), OBC-NCL (3 years), PwBD (10 years), Ex-Servicemen and other categories as per rules.
- **Qualification:** the group-wise table in Annexure-VIII is common to T-3 and T-4. Summary:

| Group | Required qualification (summary) |
|---|---|
| A - Agriculture | Bachelor's degree in Agriculture / Horticulture / Agricultural Engineering / Agro-forestry / Food Science / Biotechnology / Environmental Science / Home Science / Community Science / Natural Farming |
| B - Animal Science | B.V.Sc. & A.H. |
| C - Fisheries Science | B.F.Sc.; plus, provisionally per notice dated 18.12.2026, B.Sc. Aquaculture, B.Sc. Zoology, B.Sc. Industrial Fisheries and B.Sc. Zoology (Model 2 Aquaculture), subject to the outcome of WP(C) No. 43825/2026 |
| D - Social Science (Home Science/Community Science) | Bachelor's degree in Home Science / Community Science |
| E - Civil Engineering | B.Tech./B.E. or three-year Diploma in Civil Engineering |
| F - Agricultural Engineering | B.Tech./B.E. or three-year Diploma in Agricultural Engineering / Mechanical Engineering / Textile Technology / Fiber Processing Engineering |
| G - Electrical Engineering | B.Tech./B.E. or three-year Diploma in Electrical Engineering |
| H - Electronics & Instrumentation Engineering | B.Tech./B.E. or three-year Diploma in Electronics Engineering / Electronics & Instrumentation Engineering |
| I - Library/Information Science/Documentation | Bachelor's degree in Library Science / Library & Information Science |
| J - Information Technology | Bachelor's degree in Computer Application / Computer Science / IT, or B.Tech/BE in IT / CS / ECE |

- **Application fee for T-3 only:** UR Rs. 300; EWS/OBC Rs. 150; SC/ST/PwBD/Women/Transgender/Ex-Servicemen NIL. For both posts: UR Rs. 600; EWS/OBC Rs. 300; reserved categories NIL.
- You may choose **only one functional group**. If you apply for both T-3 and T-4, the group must be one of A, B, C, D, J and the same group applies to both posts.

## 4. T-3 examination pattern

**Preliminary CBT (Paper-I) - common for T-3 and T-4:** GK 25 + General English 25 + Quantitative Aptitude 25 + General Agriculture 25 = 100 questions, 60 minutes, +1 / -0.25; qualifying UR 30%, EWS/OBC 25%, SC/ST/PwBD 20%; shortlisting 1:15 of group vacancies, category-wise. The same Paper-I is used for both posts.

**Mains CBT (Paper-II) - T-3:** 100 questions x 3 marks = 300 marks, 120 minutes, -1 per wrong answer, set from the syllabus of the group chosen. Merit and selection are based on Mains only. Detailed rules, scoring formulas and the wording ambiguity on negative marking are covered in the Complete Exam Guide and in `04_EXAM_PATTERN_AND_MARKING/T3/`.

## 5. T-3 Mains syllabus - group-wise scope and T-3-only groups

| Group | T-3 vacancies | T-4 post also exists? | Mains syllabus scope (summary) |
|---|---:|---|---|
'''
for g in 'ABCDEFGHIJ':
    code, name, ur, obc, sc, st, ews, t3, t4ur, t4obc, t4sc, t4st, t4ews, t4 = [v for v in VAC if v[0] == g][0]
    md += '| %s - %s | %d | %s | %s |\n' % (g, GROUPS[g][0], t3, ('Yes (%d posts)' % t4 if t4 else 'No - T-3 only'), GROUPS[g][1])
md += '''
**T-3-only groups at a glance:** E Civil Engineering (51), F Agricultural Engineering (42), G Electrical Engineering (35), H Electronics & Instrumentation Engineering (25), I Library/Information Science/Documentation (59). These five groups have **no T-4 vacancies**, so a T-4 aspirant cannot choose them, while a T-3 aspirant can.

**Syllabus source of truth:** the official ICAR syllabus OM dated 28.09.2026 (English 35 pages, Hindi 47 pages) is saved in `03_OFFICIAL_SYLLABUS/`. The T-3 compilation `T3_Complete_Syllabus.pdf` in `03_OFFICIAL_SYLLABUS/T3/` contains the scheme, the common Preliminary syllabus and all ten group syllabi. The clean searchable copy and the unit-by-unit tracker rows are derived from that PDF.

## 6. How to prepare for T-3 with this repository

### 6.1 Choose your group first
- Match your degree to Annexure-VIII, check vacancy numbers (Group A has 699 posts, Groups D/E/H have 5, 51 and 25), and think about the syllabus you can master in the time available.
- If you are applying for both posts, choose from A, B, C, D, J only.
- Not sure yet? Follow the common Prelims plan and delay the Mains group investment until you decide; the 30-day plan's Mains column is marked as pending selection in that case.

### 6.2 Study sequence (see `10_30_DAY_STUDY_PLAN/` for the full plan)
| Phase | Days | Prelims | Mains (your group) |
|---|---|---|---|
| Base | 1-7 | GK, English, Quant fundamentals; start General Agriculture | First blocks of the group syllabus; one-page sheets per block |
| Completion | 8-14 | Finish Prelims syllabus; attempt historical 2016 Part I as a diagnostic | Next blocks; attempt the group sectional practice set untimed |
| Practice | 15-21 | Full-length Prelims Mock 01 and Mock 02 with 90-minute analysis each | Finish remaining blocks; timed sectional set; list weak blocks |
| Revision | 22-26 | Re-attempt wrong questions; four Mains revision passes; timed simulation | Four passes over all blocks; one-liners; timed re-attempt |
| Final | 27-30 | Only rapid revision, one simulation, error log, logistics | One-liners, definitions, formula/scientist lists, practice set |

### 6.3 T-3 resources in this repository
| Need | Where |
|---|---|
| Official syllabus and scheme | `03_OFFICIAL_SYLLABUS/T3/T3_Complete_Syllabus.pdf` and the official English/Hindi PDFs |
| Pattern, marking, vacancies | `04_EXAM_PATTERN_AND_MARKING/T3/T3_Exam_Pattern_And_Marking_Scheme.pdf` |
| Preliminary notes | `08_STUDY_MATERIAL/General_Knowledge`, `General_English`, `Quantitative_Aptitude`, `General_Agriculture` |
| Mains notes (your group) | `08_STUDY_MATERIAL/T3_Technical/Group_<X>_..._Technical_Notes.pdf` (A-J) and the compendium |
| Revision notes | `08_STUDY_MATERIAL/Revision_Notes/` (formula sheet, 150 one-liners, error-log template, last-7-days strategy) |
| Prelims practice | 200 original MCQs + 2 full-length mocks in `09_PRACTICE_QUESTIONS/` (AI-original, NOT PYQs) |
| Mains practice | `09_PRACTICE_QUESTIONS/T3_Mains_MCQ/` - sectional sets for all ten groups (A: 15 Q; B-J: 10 Q each) with keys and explanations |
| T-3 plan | `10_30_DAY_STUDY_PLAN/T3_Preparation/T3_30_Day_Plan_Technical_Track.pdf` (group-wise tracks A-J) |
| Trackers | `11_TRACKERS_AND_DASHBOARD/` - use the T-3 sheets |
| Historical paper | `05_PREVIOUS_YEAR_QUESTION_PAPERS/Combined_Examinations/T3_2016_CCIITA_Question_Paper_Scan_UnofficialHost.pdf` (old scheme, 2016) |

### 6.4 What the 2016 paper tells us (and what it does not)
The only official historical paper is the 2016 T-3 CCIITA booklet (old single 2-hour paper). Analysis of its 100 questions (`07_PYQ_ANALYSIS/`) shows the historical weight of areas such as General Knowledge (geography, polity, history, static GK, economy, sports), English grammar and vocabulary, arithmetic (profit and loss, number system, mensuration, time-work, time-speed-distance, interest) and, within agricultural science, biotechnology, plant pathology, plant breeding, genetics, ecology, dairy and entomology. These are **HISTORICAL REFERENCE** only: the 2026 Prelims is a different 4-section paper, and a topic absent in 2016 can certainly appear in 2026. The Top-100 priority topic list flags 9 syllabus-expected topics for which the 2016 paper gives no evidence.

### 6.5 A realistic note on 90%+
A 90%+ score (Prelims 90+/100, Mains 270+/300) is a demanding practice target used in the plan. It is **not** an official cut-off and **no selection is guaranteed**. Actual cut-offs depend on the number and standard of candidates, the paper difficulty and the vacancy position.

## 7. Application and exam-day checklist for T-3 candidates
- Application window: 18.11.2026 to 31.12.2026, 11:59 PM (extended). Verify fee-payment and correction-window notices on asrb.gov.in if you act after 17.12.2026.
- Carry the admit card (asrb.gov.in only), the original photo ID uploaded in the application, and two passport-size coloured photographs.
- No smart phones or electronic gadgets on the centre premises.
- Reporting time, gate-closing time, shift and city are NOT ANNOUNCED as on 20.12.2026 - the admit card is authoritative.
- Queries: t3t42026@asrb.gov.in; 011-25846166 / 25848172 (Extn. 314).
'''
R(md, 'T3_Exam_Guide', 'T-3 Exam Guide - Technical Assistant (ICAR Institutes)')

# =====================================================================  3. T-4 Exam Guide
md = '''# T-4 Exam Guide - Senior Technical Assistant in KVKs of ICAR

> **Scope.** This guide is for the **Senior Technical Assistant (T-4)** post in Krishi Vigyan Kendras (KVKs) of ICAR under the Centralized Combined Examination-2026. Verified position as on 20 December 2026 from the official notification (11.11.2026), notices (17.12.2026, 18.12.2026) and syllabus OM (28.09.2026). Not an official ASRB publication.

## 1. Post profile

| Item | Details | Status |
|---|---|---|
| Post | Senior Technical Assistant (T-4) in KVKs of ICAR | OFFICIALLY CONFIRMED |
| Employer | ICAR - Krishi Vigyan Kendras (KVKs) | OFFICIALLY CONFIRMED |
| Pay Level | Level 6 of the 7th CPC Pay Matrix (Rs. 35,400 - 1,12,400) | OFFICIALLY CONFIRMED |
| Vacancies | **139** (tentative) in **five** functional groups only: A (73), B (9), C (7), D (2), J (48) | OFFICIALLY CONFIRMED (numbers tentative) |
| Functional groups available | A Agriculture; B Animal Science; C Fisheries Science; D Social Science-Home Science/Community Science; J Information Technology | OFFICIALLY CONFIRMED |
| Groups NOT available for T-4 | E Civil Engineering; F Agricultural Engineering; G Electrical Engineering; H Electronics & Instrumentation Engineering; I Library/Information Science/Documentation | OFFICIALLY CONFIRMED |
| Selection | Same two-stage process as T-3: common Preliminary CBT (qualifying; shortlisting 1:15 group-wise, category-wise) + Mains CBT in the chosen group (merit only); no interview | OFFICIALLY CONFIRMED |

**Important structural fact:** T-4 is **not** a separate examination. The notification, the Preliminary paper and the syllabus are shared with T-3. What differs is the post, the pay level, the vacancies, the set of groups open (five instead of ten), the application fee and the separate merit list.

## 2. T-4 vacancies - full break-up (Annexure-VII)

''' + vac_table(with_cats=True) + '''
Notes:
- **73 of the 139 T-4 posts (about 53%) are in Group A (Agriculture)** and **48 (about 35%) in Group J (Information Technology)**; together they account for 121 of 139 posts.
- Group D has only 2 posts (both UR) and Group C only 7. Factor this into your group choice.
- The figures are tentative; the notification reserves the right to vary them. Category key: UR - Unreserved, OBC - Other Backward Classes, SC - Scheduled Caste, ST - Scheduled Tribe, EWS - Economically Weaker Section.

## 3. T-4 eligibility (verify in Annexure-V and Annexure-VIII of the notification)

- **Age:** 21 to 30 years as on the closing date of online application; relaxable for SC/ST (5 years), OBC-NCL (3 years), PwBD (10 years), Ex-Servicemen and other categories as per rules.
- **Qualification:** the educational qualification table in Annexure-VIII is **common to T-3 and T-4** and is applied group-wise. For T-4 the relevant groups and their qualifications are:

| Group | T-4 posts | Required qualification (summary) |
|---|---:|---|
| A - Agriculture | 73 | Bachelor's degree in Agriculture / Horticulture / Agricultural Engineering / Agro-forestry / Food Science / Biotechnology / Environmental Science / Home Science / Community Science / Natural Farming |
| B - Animal Science | 9 | B.V.Sc. & A.H. |
| C - Fisheries Science | 7 | B.F.Sc.; plus, provisionally per notice dated 18.12.2026, B.Sc. Aquaculture, B.Sc. Zoology, B.Sc. Industrial Fisheries and B.Sc. Zoology (Model 2 Aquaculture), subject to the outcome of WP(C) No. 43825/2026 (Kerala High Court order dated 16.12.2026) |
| D - Social Science (Home Science/Community Science) | 2 | Bachelor's degree in Home Science / Community Science |
| J - Information Technology | 48 | Bachelor's degree in Computer Application / Computer Science / IT, or B.Tech/BE in IT / CS / ECE |

- **Fisheries notice in practice:** the 18.12.2026 notice is a **provisional** permission for the four additional degrees; the fee is non-refundable and the admission is subject to the court case. If you rely on it, keep the notice saved (`01_OFFICIAL_NOTIFICATIONS/Recruitment_Updates/ASRB_2026_Notice_Fisheries_Eligibility_2026-12-18.pdf`).
- **Fee for T-4 only:** UR Rs. 300; EWS/OBC Rs. 150; SC/ST/PwBD/Women/Transgender/Ex-Servicemen NIL. For both posts: UR Rs. 600; EWS/OBC Rs. 300; reserved categories NIL.

## 4. T-4 examination pattern - identical to T-3

**Preliminary CBT (Paper-I) - common:** General Knowledge 25 + General English 25 + Quantitative Aptitude 25 + General Agriculture 25 = 100 questions, 60 minutes, +1 / -0.25, no rounding. Qualifying marks: UR 30%, EWS/OBC 25%, SC/ST/PwBD 20%. Shortlisting for Mains: 1:15 of the vacancies of each functional group, category-wise, on Preliminary marks / normalized marks. If you apply for both T-3 and T-4, you write this one common Preliminary paper.

**Mains CBT (Paper-II) - group-specific:** 100 questions x 3 marks = 300 marks, 120 minutes, -1 per wrong answer, from the syllabus of the group chosen (A, B, C, D or J for T-4). **Final merit and selection are based on Mains only.** Tie-breaking rules are summarised in the Complete Exam Guide (Prelims marks, then Prelims Quantitative Aptitude marks, then older age / alphabetical order).

**Negative-marking wording:** the notification says "1/3 marks (i.e. 1 marks)" per wrong answer; the syllabus OM says "1 mark i.e 0.33 per wrong answer". One-third of 3 marks = 1 mark. All formulas in this repository use -1 per wrong answer.

## 5. T-4 Mains syllabus - five groups

| Group | Name | T-4 posts | Mains syllabus scope (summary; the official PDF is authoritative) |
|---|---|---:|---|
'''
for g in ['A', 'B', 'C', 'D', 'J']:
    code, name, ur, obc, sc, st, ews, t3, t4ur, t4obc, t4sc, t4st, t4ews, t4 = [v for v in VAC if v[0] == g][0]
    md += '| %s | %s | %d | %s |\n' % (g, name, t4, GROUPS[g][1])
md += '''
The T-4 syllabus is **exactly the same syllabus** as the T-3 syllabus for these five groups (official OM dated 28.09.2026). The T-4 compilation `03_OFFICIAL_SYLLABUS/T4/T4_Complete_Syllabus.pdf` contains the scheme, the common Preliminary syllabus and the syllabi of Groups A, B, C, D and J. It does not artificially differentiate the content from T-3.

## 6. How to prepare for T-4 with this repository

### 6.1 Decide your group carefully
- Your degree must fit the group; among the degrees that fit more than one group (for example, Agriculture graduates may fit A, and Home Science graduates may fit A or D), compare vacancies and syllabus overlap.
- Groups A (73) and J (48) have the most posts; C (7) and D (2) have very few. A larger group usually means more competition too; no cut-off or applicant data is published yet, so do not assume anything about "easy" groups.
- You may choose **one group only**, and if applying for both T-3 and T-4 it must be one of A, B, C, D, J.

### 6.2 Study sequence (see `10_30_DAY_STUDY_PLAN/`)
| Phase | Days | Prelims (common with T-3) | Mains (your T-4 group) |
|---|---|---|---|
| Base | 1-7 | GK, English, Quant fundamentals; General Agriculture | First blocks of your group syllabus (Groups B/C/D/J tracks start here; Group A uses the master table) |
| Completion | 8-14 | Finish Prelims syllabus; attempt the historical 2016 Part I as a diagnostic | Next blocks; attempt the group sectional practice set untimed |
| Practice | 15-21 | Full-length Prelims Mock 01 and Mock 02 with analysis | Finish remaining blocks; timed sectional set; weak-block list |
| Revision | 22-26 | Re-attempt wrong questions; four Mains revision passes; timed simulation | Four passes; one-liners; timed re-attempt |
| Final | 27-30 | Only rapid revision, one simulation, error log, logistics | One-liners, definitions, formulas, practice set |

### 6.3 T-4 resources in this repository

| Need | Where |
|---|---|
| Official syllabus and scheme | `03_OFFICIAL_SYLLABUS/T4/T4_Complete_Syllabus.pdf` and the official English/Hindi PDFs (same file as T-3) |
| Pattern, marking, vacancies | `04_EXAM_PATTERN_AND_MARKING/T4/T4_Exam_Pattern_And_Marking_Scheme.pdf`; full category break-up above |
| Preliminary notes | `08_STUDY_MATERIAL/General_Knowledge`, `General_English`, `Quantitative_Aptitude`, `General_Agriculture` |
| Mains notes (Groups A, B, C, D, J) | `08_STUDY_MATERIAL/T4_Technical/Group_<X>_..._Technical_Notes.pdf` and the compendium |
| Revision notes | `08_STUDY_MATERIAL/Revision_Notes/` |
| Prelims practice | 200 original MCQs + 2 full-length mocks in `09_PRACTICE_QUESTIONS/` |
| Mains practice | `09_PRACTICE_QUESTIONS/T4_Mains_MCQ/` - sectional sets for A, B, C, D, J (A: 15 Q; others 10 Q) with keys and explanations; **AI-original, not PYQs** |
| T-4 plan | `10_30_DAY_STUDY_PLAN/T4_Preparation/T4_30_Day_Plan_Technical_Track.pdf` |
| Trackers | `11_TRACKERS_AND_DASHBOARD/` - use the T-4 sheets (T-4 syllabus completion, T-4 Mains mock tests) |
| Historical papers | **None for T-4.** Do not trust unverified "T-4 previous year papers". |

### 6.4 Honest warning: no T-4 previous-year paper exists in this repository
No verifiable official T-4 (Senior Technical Assistant, KVKs) question paper or answer key was found for any year. The 2016 paper collected here is a **T-3** paper (Technical Assistant, ICAR institutes) under an old single-paper scheme, and the third-party AgriDots reconstruction is not official. Every T-4 practice question in `09_PRACTICE_QUESTIONS/T4_Mains_MCQ/` is original AI-generated practice written from the official syllabus. Do not treat any coaching claim of "T-4 PYQs" as official without a verifiable ASRB/ICAR source.

### 6.5 The 90%+ target
Prelims 90+/100 and Mains 270+/300 are aspirational **practice targets** in the plan, not official cut-offs, and no selection is guaranteed. Prelims is qualifying only: do not neglect it (you must cross 30%/25%/20% and be in the top 1:15 of your group), but invest your main effort in the Mains group syllabus because that is what decides merit.

## 7. Application and exam-day checklist for T-4 candidates
- Application window: 18.11.2026 to 31.12.2026, 11:59 PM (extended). Verify fee-payment and correction-window notices on asrb.gov.in if you act after 17.12.2026.
- Carry the admit card (download from asrb.gov.in only), the original photo ID uploaded in your application, and two passport-size coloured photographs.
- Smart phones, smart devices and electronic gadgets are prohibited on the centre premises.
- Reporting time, gate-closing time, shift and exam city are NOT ANNOUNCED as on 20.12.2026. Read the admit card when released.
- Queries: t3t42026@asrb.gov.in; 011-25846166 / 25848172 (Extn. 314).
'''
R(md, 'T4_Exam_Guide', 'T-4 Exam Guide - Senior Technical Assistant (KVKs of ICAR)')

# =====================================================================  4. Exam Comparison
md = '''# T-3 vs T-4 Examination Comparison - ICAR-ASRB 2026

> Verified position as on 20 December 2026, from the combined notification dated 11.11.2026, the notices dated 17.12.2026 and 18.12.2026, and the syllabus OM dated 28.09.2026. Not an official ASRB publication. This comparison is factual; it does not recommend one post over the other.

## 1. Head-to-head comparison

| Parameter | Technical Assistant (T-3) | Senior Technical Assistant (T-4) |
|---|---|---|
| Department / place of posting | ICAR Institutes | Krishi Vigyan Kendras (KVKs) of ICAR |
| Pay Level (7th CPC) | Level 5: Rs. 29,200 - 92,300 | Level 6: Rs. 35,400 - 1,12,400 |
| Total vacancies (tentative) | **1,254** | **139** |
| Functional groups with vacancies | All ten: A, B, C, D, E, F, G, H, I, J | Only five: A, B, C, D, J |
| Agriculture (A) | 699 | 73 |
| Animal Science (B) | 115 | 9 |
| Fisheries Science (C) | 90 | 7 |
| Social Science - Home Science/Community Science (D) | 5 | 2 |
| Civil Engineering (E) | 51 | No vacancy |
| Agricultural Engineering (F) | 42 | No vacancy |
| Electrical Engineering (G) | 35 | No vacancy |
| Electronics & Instrumentation Engineering (H) | 25 | No vacancy |
| Library/Information Science/Documentation (I) | 59 | No vacancy |
| Information Technology (J) | 133 | 48 |
| Notification | Combined F. No. 2(2)/2025-Exam dated 11.11.2026 | Same combined notification |
| Preliminary examination | Same common Paper-I (GK 25, English 25, QA 25, General Agriculture 25; 100 Q; 60 min; +1 / -0.25) | Same common Paper-I |
| Shortlisting for Mains | 1:15 of vacancies of the functional group, category-wise | Same ratio for T-4 vacancies |
| Mains examination | 100 Q x 3 = 300 marks, 120 min, -1 per wrong; syllabus of the chosen group (A-J) | Same pattern; syllabus of the chosen group (only A, B, C, D, J) |
| Mains syllabus content | Common OM dated 28.09.2026 | **Same OM, same syllabus** for the five common groups; no separate T-4 syllabus exists |
| Merit / selection | Mains aggregate only; no interview | Mains aggregate only; no interview; separate merit list |
| Tier of merit list | T-3 merit list | T-4 merit list |
| Educational qualification (Annexure-VIII) | Common table applied to all ten groups | Same common table, applied to the five groups with vacancies |
| Age limit | 21-30 years (relaxations as per rules) | Same |
| Application fee - own post only | UR Rs. 300; EWS/OBC Rs. 150; SC/ST/PwBD/Women/Transgender/Ex-Servicemen NIL | UR Rs. 300; EWS/OBC Rs. 150; SC/ST/PwBD/Women/Transgender/Ex-Servicemen NIL |
| Application fee - both posts | UR Rs. 600; EWS/OBC Rs. 300; reserved categories NIL | Same (combined form) |
| Application window | 18.11.2026 to 31.12.2026, 11:59 PM (extended) | Same |
| Preliminary CBT date | February 2027 (tentative; exact date NOT ANNOUNCED) | Same paper, same date |
| Mains CBT date | NOT ANNOUNCED | NOT ANNOUNCED |
| Historical previous-year papers | One official 2016 T-3 paper scan + Part-I key (old scheme, unofficial host) | **None found** |
| AI-original practice in this repository | 200 Prelims MCQs + 2 Prelims mocks + 105 Mains sectional questions (A-J) | 200 Prelims MCQs + 2 Prelims mocks + 55 Mains sectional questions (A, B, C, D, J) |
| 30-day plan | `10_30_DAY_STUDY_PLAN/T3_Preparation/T3_30_Day_Plan_Technical_Track.pdf` | `10_30_DAY_STUDY_PLAN/T4_Preparation/T4_30_Day_Plan_Technical_Track.pdf` |
| Dedicated guide | `13_FINAL_REPORT/T3_Exam_Guide.pdf` | `13_FINAL_REPORT/T4_Exam_Guide.pdf` |

## 2. Questions candidates usually ask (factual answers)

**Is the exam different for T-3 and T-4?** No. There is one combined notification, one common Preliminary paper and one common syllabus OM. The Mains paper depends on your functional group, not on the post. T-4 applicants simply have fewer groups to choose from.

**Can I apply for both posts?** Yes. The application form allows T-3 only, T-4 only or both. If you apply for both you must choose **one functional group**, which must have vacancies in T-4 (A, B, C, D or J), pay the "both posts" fee, and sit the common Preliminary paper once. Separate merit lists are prepared for T-3 and T-4.

**Why does T-4 have no engineering or library groups?** The T-4 posts are in KVKs and are only in the five groups listed in Annexure-VII. Groups E, F, G, H and I are T-3 only. This is a vacancy fact, not a syllabus restriction.

**Is the T-4 syllabus different from T-3?** No. The syllabus OM dated 28.09.2026 is common. This repository therefore uses the same official syllabus content for both posts and does not invent a separate T-4 syllabus.

**Which post has better prospects?** That is a personal decision. Factually: T-4 carries Pay Level 6 against Level 5 for T-3, but T-4 has only 139 posts (against 1,254) and only five groups. Vacancy numbers are tentative. No applicant-count, cut-off or difficulty data for 2026 has been published, so this repository makes no recommendation and no prediction.

**Is the Preliminary paper the same for both?** Yes - same paper, same 100 questions, same 60-minute duration, same +1 / -0.25 marking. Its marks are used for shortlisting (1:15, category-wise) and tie-breaking, not for the final merit list.

**Are the historical (2016) papers useful for T-4?** Only indirectly. The 2016 paper is a T-3 paper from an older single-paper scheme. No authentic T-4 paper was found. Use the 2016 analysis as a general guide to historical topic emphasis, not as a model of 2026.

## 3. Group-wise map - who can apply for which post

| Group | Could apply for T-3? | Could apply for T-4? | If applying for both, is this group allowed? |
|---|---|---|---|
| A - Agriculture | Yes (699 posts) | Yes (73 posts) | Yes |
| B - Animal Science | Yes (115) | Yes (9) | Yes |
| C - Fisheries Science | Yes (90) | Yes (7; see 18.12.2026 provisional eligibility notice) | Yes |
| D - Social Science (Home Science/Community Science) | Yes (5) | Yes (2) | Yes |
| E - Civil Engineering | Yes (51) | No | No - T-3 only |
| F - Agricultural Engineering | Yes (42) | No | No - T-3 only |
| G - Electrical Engineering | Yes (35) | No | No - T-3 only |
| H - Electronics & Instrumentation Engineering | Yes (25) | No | No - T-3 only |
| I - Library/Information Science/Documentation | Yes (59) | No | No - T-3 only |
| J - Information Technology | Yes (133) | Yes (48) | Yes |

## 4. Where the pattern, fees and notices are documented

| Topic | File in this repository |
|---|---|
| Notification (main and cover copy) | `01_OFFICIAL_NOTIFICATIONS/Combined_Notification/` |
| Extension notice 17.12.2026, Fisheries notice 18.12.2026 | `01_OFFICIAL_NOTIFICATIONS/Recruitment_Updates/` |
| Schedule status and exam-day instructions | `02_EXAM_DATES_AND_TIMINGS/` |
| Official syllabus (English, Hindi) and T-3/T-4 compilations | `03_OFFICIAL_SYLLABUS/` |
| Detailed pattern and this comparison | `04_EXAM_PATTERN_AND_MARKING/Comparison/T3_vs_T4_Exam_Comparison.pdf` |
| Missing and unresolved items | `12_SOURCE_REGISTER/Missing_Documents.xlsx` |
'''
R(md, 'Exam_Comparison', 'T-3 vs T-4 - Exam Comparison (ICAR-ASRB 2026)')

# =====================================================================  5. Preparation Roadmap
md = '''# Preparation Roadmap - ICAR-ASRB 2026 (T-3 and T-4)

> Original AI-assisted roadmap prepared on 20 December 2026 from the official notification and syllabus. Not an official ASRB/ICAR document. **90%+ is an aspirational target, not a guarantee.** Dates depend on ASRB announcements: the Preliminary CBT is only tentatively placed in February 2027 and the exact date is NOT ANNOUNCED.

## 1. Roadmap in one view

| Phase | When (indicative) | Goal | Exit gate (you are ready to move on when...) |
|---|---|---|---|
| **Phase 0 - Decide and apply** | Now to 31 December 2026 | Application done correctly; group chosen; repository mapped | Application submitted and confirmation saved; fee paid; group chosen from a group you are eligible for and that has vacancies for the post(s) you chose |
| **Phase 1 - Foundation** | About 4 weeks | All four Preliminary subjects covered at base level; first Mains blocks done | Sectional test average 60%+; one-page sheet per Mains block |
| **Phase 2 - Syllabus completion and practice** | About 4 weeks | Prelims syllabus completed once; 2016 paper used as diagnostic; Mains blocks continue | Sectional test 65%+; group sectional set attempted; error log running |
| **Phase 3 - Mock tests and Mains consolidation** | About 3 weeks | Two full-length Prelims mocks analysed; all Mains blocks finished once | Mock 1 70%+, Mock 2 75%+; timed Mains set attempted; weak blocks listed |
| **Phase 4 - Revision and simulation** | About 2 weeks | Four Mains revision passes; wrong questions re-attempted; timed simulation | Re-test 80%+; error log reduced to unresolved items only |
| **Phase 5 - Final week and exam day** | Last 7 days | Rapid revision only; one full simulation; logistics ready | 85-90%+ on last simulation; admit card and documents packed (admit card NOT RELEASED yet) |
| **Phase 6 - After the Prelims** | After the exam | Check tentative key, objections (Rs. 50/question, online only), then intensify Mains revision | Mains date tracked on asrb.gov.in; Mains plan restarted from the group syllabus |

If ASRB announces a date that gives more or less time than these indicative weeks, **stretch or compress Phases 1-4, never Phase 0 or Phase 5**.

## 2. Phase 0 - Decide and apply (now to 31 December 2026)

1. **Read the official notification** (`01_OFFICIAL_NOTIFICATIONS/Combined_Notification/ASRB_2026_Notification_2026-11-11.pdf`) - at least the post details, Annexure-V (rules: age, fee) and Annexure-VIII (qualifications).
2. **Check your eligibility for your intended group.** Remember the 18.12.2026 Fisheries notice for Group C (provisional).
3. **Choose your path:** T-3 only, T-4 only, or both. If both, your group must be A, B, C, D or J.
4. **Choose one functional group.** Use the comparison and vacancy tables in `13_FINAL_REPORT/Exam_Comparison.pdf` and `04_EXAM_PATTERN_AND_MARKING/`. Read the group syllabus summary and the group's notes in `08_STUDY_MATERIAL/` before committing.
5. **Apply and pay.** The last date of online application is 31.12.2026, 11:59 PM. The 17.12.2026 notice does not restate the fee-payment or correction-window dates - check asrb.gov.in / the application portal.
6. **Save** the application confirmation, fee receipt and the photo ID details in a safe folder.
7. **Bookmark the official sources:** https://asrb.gov.in/ and the application portal. Do not rely on coaching social-media posts for dates.

**If you are still undecided about the group:** start the common Prelims preparation immediately (it is identical for everyone) and treat the Mains column in the 30-day plan as pending until you decide. Do not spend weeks on a group you may not choose.

## 3. Phase 1 - Foundation (indicative 4 weeks)

| Week | Prelims (all candidates) | Mains (your group - see the group track) | Practice and check |
|---|---|---|---|
| 1 | GK: polity, history, geography, economy, science basics. English: grammar essentials, vocabulary. Quant: number system, percentage, ratio, interest. Agriculture: agronomy and crops | First 4-5 blocks of your group syllabus: read, make one-page sheets | 25 MCQs per subject per day; one sectional test (50 Q) |
| 2 | GK: static GK, environment, current-affairs framework. English: idioms, error spotting, comprehension. Quant: profit/loss, time-work, time-speed-distance. Agriculture: soil science, plant breeding basics | Next 4-5 blocks | Sectional test (50 Q); start error log analysis |
| 3 | GK revision + one-liners. English revision. Quant: geometry, mensuration, trigonometry, statistics. Agriculture: pathology, entomology, extension, economics | Next 4-5 blocks | Sectional test (50 Q); retest last week's errors |
| 4 | Full Prelims revision; attempt the historical 2016 Part I (85 Q in 2 hours) as a diagnostic and tag topics | Finish first-pass coverage of simpler blocks; attempt your group's sectional practice set untimed | Record diagnostic result; list 5 weak topics per subject |

**Exit gate:** sectional average 60%+; you can reproduce each block's one-page sheet from memory.

## 4. Phase 2 - Syllabus completion and practice (indicative 4 weeks)

| Week | Prelims | Mains | Practice and check |
|---|---|---|---|
| 5-6 | Complete remaining Prelims topics (agricultural engineering basics, post-harvest, animal science, fisheries, horticulture; quant data interpretation; English comprehension) | Continue blocks; one-page sheets | 50 mixed MCQs daily; timed sectional (15 min per 25 Q) |
| 7 | Revise weak topics from Phase 1; speed practice | Attempt group sectional set under time (about 1.2 min per question) | Record every wrong answer in the error log |
| 8 | Consolidate notes/one-liners in your own words; formula sheet memorised; first full-length mock under exam conditions | Revision pass 1 of completed blocks | Full-length Prelims Mock 01: aim 70%+; analyse for 90 minutes |

**Exit gate:** sectional 65%+; Mock 01 score logged; timed Mains set attempted.

## 5. Phase 3 - Mock tests and Mains consolidation (indicative 3 weeks)

| Week | Prelims | Mains | Practice and check |
|---|---|---|---|
| 9 | Repair weak areas from Mock 01; 50 mixed MCQs daily | Finish the remaining blocks; begin revision pass 2 | Re-test Mock 01 wrong questions |
| 10 | Full-length Prelims Mock 02 (aim 75%+); 90-minute analysis | Group sectional re-attempt; revise weak blocks | Record in `Mock_Test_Tracker.xlsx` |
| 11 | Mixed practice + speed; second pass over all one-liners | Revision pass 3; one-liners, definitions, scientists/institutions | Timed sectional test (50 Q) |

**Exit gate:** Mock 2 at 75%+; every Mains block read at least once; timed Mains set attempted.

## 6. Phase 4 - Revision and simulation (indicative 2 weeks)

- **Prelims:** re-attempt only wrong/marked questions of Mocks 1-2, daily 50-question mixed sets at exam pace (about 36 seconds per question), and one full re-test.
- **Mains:** revision pass 4 over the whole group syllabus; recite one-liners and formula/scientist/institution lists; one timed simulation of your sectional set.
- **Error log:** classify errors by cause (concept gap, misread, silly calculation, guess, time pressure, fact not revised); pick the single largest cause and attack it.
- **Target:** 80%+ on re-tests; error log reduced to unresolved items only.

## 7. Phase 5 - Final week and exam day

| Day before exam | What to do |
|---|---|
| 7-5 | Only rapid revision: one-liners, formula sheet, must-recall list, error-log final pass. No new topics. |
| 4-2 | One light full-length simulation at the same time of day as the expected session; review; check admit card and centre logistics when released. |
| 1 | Light revision until early evening; pack admit card, original photo ID, two passport-size photographs, simple stationery; check the centre route; sleep 7-8 hours. |
| Exam day | Follow the admit card (reporting time NOT ANNOUNCED yet); no electronic gadgets; attempt according to the time plan in `10_30_DAY_STUDY_PLAN/Exam_Strategy/Exam_Day_Strategy_And_Time_Management.pdf`. |

**Prelims time plan (60 min):** first pass over everything you know; second pass on marked questions using the elimination rule; no blind guessing; final palette check.

## 8. Phase 6 - After the Prelims (towards the Mains)

1. **Watch asrb.gov.in** for the tentative answer key; compare your responses; raise online objections only where you are confident (Rs. 50 per question, non-refundable, online only).
2. **Do not wait for the result to start Mains revision.** The Mains paper is 300 marks and decides merit; the gap between the Prelims and Mains is usually short.
3. **Restart the 30-day plan at the Mains-focused portion** (the group syllabus revision passes). Convert your notes into one-liners and question banks.
4. **When the Mains admit card arrives,** read the reporting time, shift and city and update `02_EXAM_DATES_AND_TIMINGS`.

## 9. Weekly rhythm (6-9 focused hours per day)

| Slot | Full-time (about 9 h) | Working (about 6 h) |
|---|---|---|
| 1 | 1.5 h Prelims subject 1 + flash cards | 1 h Prelims subject 1 |
| 2 | 1.5 h Prelims subject 2 + 25 MCQs | 1 h Prelims subject 2 + 25 MCQs |
| 3 | 2 h Mains group block + one-page sheet | 1.5 h Mains group block |
| 4 | 1 h second MCQ set / re-do wrong questions | 1 h MCQ set / wrong questions |
| 5 | 1 h active recall of yesterday's sheets | 0.5 h active recall |
| 6 | 1 h mock or error-log work | 1 h mock (on chosen days) or error log |
| Buffer | 1 h current affairs, exercise, planning | Weekends: full-length mocks and extra Mains reading |

**Rules:** active recall over re-reading; every mistake into the error log; mocks at the same time of day with no pauses; sleep 7-8 hours; never skip revision or mock analysis - cut new reading instead.

## 10. Milestone dashboard (fill from your trackers)

| Milestone | Target | Where to record | Achieved (date / score) |
|---|---|---|---|
| Application submitted and fee paid | On or before 31.12.2026 | `11_TRACKERS_AND_DASHBOARD/Study_Tracker.xlsx` or personal record |  |
| Sectional Set A (GK + English, 50 Q) | 60%+ | `Mock_Test_Tracker.xlsx` |  |
| Sectional Set B (Quant + Agriculture, 50 Q) | 65%+ | `Mock_Test_Tracker.xlsx` |  |
| Historical 2016 Part I diagnostic (85 Q) | Basis for topic tagging | `PYQ_Tracker.xlsx` |  |
| Mains group sectional set (first attempt) | Accuracy record | `T-3 Mains Mock Tests` or `T-4 Mains Mock Tests` |  |
| Prelims Mock 01 (100 Q, 60 min) | 70%+ | `Preliminary Mock Tests` |  |
| Prelims Mock 02 (100 Q, 60 min) | 75%+ | `Preliminary Mock Tests` |  |
| Prelims re-test (Mock 01 or 02) | 85-90%+ | `Preliminary Mock Tests` |  |
| Mains all blocks revision pass 4 | 100% blocks | `Syllabus_Completion.xlsx` |  |
| Mains timed simulation | 85%+ | `T-3/T-4 Mains Mock Tests` |  |
'''
R(md, 'Preparation_Roadmap', 'Preparation Roadmap - ICAR-ASRB 2026 (T-3 and T-4)')

# =====================================================================  6. Research Gaps
md = '''# Research Gaps and Missing Documents Report - ICAR-ASRB 2026

> Research cut-off: **20 December 2026**. This report states what could not be found or is not yet published, so that nothing in the repository is mistaken for confirmed information. The live register is `12_SOURCE_REGISTER/Missing_Documents.xlsx`.

## 1. What was researched and how

| Aspect | What was done |
|---|---|
| Official sources | Direct retrieval from asrb.gov.in and icar.org.in on 20 December 2026: notification (two copies), extension notice 17.12.2026, Fisheries eligibility notice 18.12.2026, English and Hindi syllabus PDFs (28.09.2026), and home-page/TSD evidence snapshots |
| Official-domain check | ASRB notice board links parsed and scanned for newer T-3/T-4 items (exam date, admit card, city intimation, shift, answer key, result, corrigendum) |
| Historical research | ASRB 02.06.2016 notice (ICAR-CRIDA copy), 2016 question booklet scan and Part-I key scan (helpBIOTECH/Google Drive), AgriDots third-party reconstruction |
| Verification tools | Direct HTTP, PyMuPDF text extraction, page-image visual checks, page counts, SHA-256 checksums; browser connection not used (see section 5) |
| Not used | Coaching claims, social-media posts, unverifiable "previous year paper" sites, pirated or paid copyrighted material |

## 2. Summary of gaps by status

| Status | Count | Meaning |
|---|---:|---|
| NOT ANNOUNCED | 8 | Officially not yet published (exam date, Mains date, timings, city, admit card, etc.) |
| NOT YET EXISTING | 2 | Cannot exist before the examination (2026 papers, keys, results) |
| NOT FOUND / unofficial host only | 6 | Historical or T-4 material not available from a verifiable official source |
| NOT PUBLISHED / NOT CREATED | 2 | No official 2026 sample papers; no automated monitoring |
| Not applicable | 1 | Separate T-3/T-4 notifications do not exist (combined notification) |

## 3. The gaps one by one

### A. Examination schedule and logistics (not yet published)
| ID | Missing item | Status | Notes and action |
|---|---|---|---|
| MIS-01 | Exact Preliminary CBT date | NOT ANNOUNCED | Only "February 2027" is tentative. Check asrb.gov.in weekly, then daily from mid-January 2027. |
| MIS-02 | Mains CBT date | NOT ANNOUNCED | To be announced in due course. |
| MIS-03 | Reporting time, gate-closing time, shift timings | NOT ANNOUNCED | The admit card is authoritative; do not rely on any unconfirmed time. |
| MIS-04 | Exam city / centre intimation | NOT ANNOUNCED | Only tentative centre lists (Annexure-II/III) are in the notification. |
| MIS-05 | Admit-card release date and link | NOT ANNOUNCED | Notification says "about one week prior" on asrb.gov.in only. |
| MIS-08 | Corrigendum to the 11.11.2026 notification | None issued as on 20.12.2026 | Check on every visit. |
| MIS-06 | Fee-payment last date after the 17.12.2026 extension | UNRESOLVED | The extension notice restated only the application last date. Verify on the application portal. |
| MIS-07 | Correction-window dates after the extension | UNRESOLVED | Originally 18-20.12.2026; not restated in the extension notice. |

### B. Examination papers, keys and results (do not exist yet)
| ID | Missing item | Status | Notes |
|---|---|---|---|
| MIS-10 | 2026 Preliminary question paper and answer key | NOT YET EXISTING | Exam not held (Prelims tentatively February 2027). |
| MIS-11 | 2026 Mains paper, keys, final answer keys, results, cut-offs | NOT YET EXISTING | Mains date not announced. |
| MIS-12 | Official 2026 sample questions / mock tests | NOT PUBLISHED | No official sample paper exists; all practice here is AI-original. |

### C. Historical previous-year material
| ID | Missing item | Status | Notes |
|---|---|---|---|
| MIS-13 | Any authentic T-4 previous-year paper (any year) | NOT FOUND | No verifiable official T-4 paper or key was located. Do not trust unverified "T-4 PYQ" material. |
| MIS-14 | T-3 previous-year papers other than 2016 | NOT FOUND | Only the 2016 CCIITA paper and its Part-I key were collected. |
| MIS-15 | Official 2016 Part-II answer key (Q86-100; Codes 01-04) | NOT FOUND in collected extract | The 2-page key scan covers Part I (Q1-85) only; Q10 is marked B+D. Part-II answers are unverified. |
| MIS-16 | Official-domain copy of the 2016 booklet and key | Unofficial host only | helpBIOTECH (Google Drive) scan; classified A-/B-equivalent, marked Unverified. |
| MIS-17 | Official-domain copy of the 02.06.2016 notice | ICAR-CRIDA copy only | Host TLS certificate expired; downloaded with curl -k; historical reference only. |

### D. Structural and operational
| ID | Missing item | Status | Notes |
|---|---|---|---|
| MIS-09 | Separate T-3 and T-4 notifications/syllabi | Not applicable | Combined notification and common syllabus; the T-3/T-4 syllabus files are the same official document. |
| MIS-18 | Automated recurring monitoring | NOT CREATED | No automation exists; updates will not arrive automatically. |
| MIS-19 | Post-notification vacancy changes | None found | Vacancies are per Annexure-VII (T-3 1,254; T-4 139). |

## 4. Wording ambiguities in official documents

| ID | Issue | Official wording | Handling in this repository |
|---|---|---|---|
| AMB-01 | Mains negative marking | Notification: "1/3 marks (i.e. 1 marks)" per wrong answer; syllabus OM: "1 mark i.e 0.33%o per wrong answer" | One-third of 3 marks = 1 mark per wrong answer; used in all formulas. |
| AMB-02 | Fee payment after extension | 17.12.2026 notice extends only the registration last date | Treated as unresolved; verify on the portal. |
| AMB-03 | Correction window after extension | Not restated | Treated as unresolved; verify on the portal. |
| AMB-04 | Tie-breaking | Mains aggregate, then Prelims marks, then Prelims Quantitative Aptitude marks, then older age / alphabetical order | Recorded as notified. |
| AMB-05 | 2016 Q10 key | Marked "B+D" in the official key | Both B and D accepted in the historical map. |
| AMB-06 | Which 2016 document is genuine | helpBIOTECH scan of the official bilingual booklet vs AgriDots reconstruction with a different question set | Scan = primary historical source (A-/B-equivalent); AgriDots = classification D, excluded from all counts. |

## 5. Verification limits and the browser extension

- The Chrome browse extension was installed on the user's request using the official install command, but the paired browser remained **paired-offline** and was not available for this research. All retrieval and verification was done with direct HTTP requests and PyMuPDF instead. This did not block the research, but it means the "as on" statements rest on the HTTP snapshots in `12_SOURCE_REGISTER/Evidence/`.
- **No recurring monitoring automation has been created.** Nothing in this repository will alert you automatically when ASRB publishes the exam date, admit card or result. `Update_History.xlsx` ("Monitoring Status") lists where and when to check manually. If automatic checks are wanted, ask for a recurring check to be created explicitly.
- Two unofficial-host historical items (the 2016 booklet scan and the signed Part-I key scan, SRC-10 and SRC-11) are marked **Unverified** because they were not obtained from an ASRB/ICAR domain, even though the scanned pages look like the official bilingual ASRB booklet and bear the ASRB signature. They are classified A-equivalent and B-equivalent and are retained as **HISTORICAL REFERENCE** only.

## 6. Claims deliberately NOT made

1. **No "top-200 MCQs based on previous-year evidence".** Only one historical paper (2016, old scheme) is available. The 200 Prelims MCQs and all Mains practice questions in `09_PRACTICE_QUESTIONS/` are original AI-generated practice mapped to the syllabus, not reconstructions of previous papers.
2. **No frequency claim beyond 2016.** All frequency numbers in `07_PYQ_ANALYSIS/` come from the 100 questions of the 2016 official-scan paper only and are labelled HISTORICAL REFERENCE. The AgriDots question set is excluded from every count.
3. **No guarantee of 90%+ or selection.** The figure is an aspirational practice target in the plan.
4. **No invented dates or timings.** Every date is sourced and labelled; unknown items are labelled NOT ANNOUNCED or UNRESOLVED.
5. **No official status for generated material.** Notes, plans, trackers, practice questions and reports are AI-assisted originals and are labelled as such.
6. **No authentic T-4 previous-year paper.** None was found; none is presented.

## 7. What would close the gaps - tracking plan

| Trigger | Action |
|---|---|
| ASRB publishes the Preliminary exam date | Save the notice to `01_OFFICIAL_NOTIFICATIONS/Recruitment_Updates/`, update `Verified_Sources.xlsx`, `Download_Register.xlsx`, `Missing_Documents.xlsx`, `Update_History.xlsx`, and `02_EXAM_DATES_AND_TIMINGS/` |
| Admit card / city intimation released | Download from asrb.gov.in only (never third-party links); record reporting time, gate-closing time and shift in `02_EXAM_DATES_AND_TIMINGS/` and the exam-day strategy |
| Fee-payment / correction notice | Verify on the application portal; update the "What IS available" sheet and the guide |
| Preliminary exam held | Save the official paper and tentative key; raise online objections (Rs. 50 per question) only if needed; re-run the PYQ analysis on the 2026 paper and clearly separate it from AI practice |
| Mains / final result published | Save the notice/result; add to the source register; note cut-offs if published |
| New corrigendum | Save without overwriting earlier notices; record in `Update_History.xlsx` and `Corrigendum/README.md` |

## 8. Bottom line

Everything that ASRB and ICAR have officially published for the 2026 T-3/T-4 examination as on 20 December 2026 is downloaded, verified and organised in this repository. Everything that is not yet published is listed above and in `Missing_Documents.xlsx` rather than guessed. The preparation material is complete and usable now, and the repository is structured so that new official documents can be dropped into the existing folders and registers without rebuilding it.
'''
R(md, 'Research_Gaps', 'Research Gaps and Missing Documents Report - ICAR-ASRB 2026')

# README for 13
io.open(os.path.join(P13, 'README.md'), 'w', encoding='utf-8', newline='\n').write('''# Final Reports (13)

All reports are AI-assisted compilations based on the official sources in `12_SOURCE_REGISTER/` and are **not** official ASRB/ICAR publications. Each PDF has a Markdown twin (`.md`).

| PDF | What it covers |
|---|---|
| `Complete_Exam_Guide.pdf` | End-to-end guide: verified snapshot, schedule status, pattern and marking for Prelims and Mains, vacancies, eligibility, groups, application and exam-day checklist, 2016 vs 2026, repository map, limitations |
| `T3_Exam_Guide.pdf` | Technical Assistant (T-3, ICAR Institutes): post profile, vacancies, eligibility, pattern, all ten groups, T-3-only groups, preparation path and resources |
| `T4_Exam_Guide.pdf` | Senior Technical Assistant (T-4, KVKs of ICAR): post profile, five groups, category-wise vacancies, fisheries eligibility notice, pattern, preparation path, no-T-4-PYQ warning |
| `Exam_Comparison.pdf` | Head-to-head T-3 vs T-4 comparison and factual answers to common questions |
| `Preparation_Roadmap.pdf` | Phase 0 (apply by 31.12.2026) to Phase 6 (after Prelims), week-by-week goals, exit gates and a milestone dashboard |
| `Research_Gaps.pdf` | Missing/unpublished items, wording ambiguities, verification limits, claims deliberately not made, tracking plan |
''')
print('final reports generated')
