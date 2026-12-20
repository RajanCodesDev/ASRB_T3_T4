# Research Gaps and Missing Documents Report - ICAR-ASRB 2026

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
