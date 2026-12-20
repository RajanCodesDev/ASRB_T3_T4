# -*- coding: utf-8 -*-
"""Verified official facts, sources and registers (research cut-off: 20 December 2026)."""

REPO = r'C:\Users\shive\Desktop\AsrbT3_T4\ICAR_ASRB_2026_COMPLETE_PREPARATION'
ROOT = r'C:\Users\shive\Desktop\AsrbT3_T4'
RESEARCH_DATE = '2026-12-20'
RESEARCH_DATE_LONG = '20 December 2026'

EXAM_NAME = 'Centralized Combined Examination-2026 for direct recruitment to the posts of Technical Assistant (T-3) in respect of ICAR Institutes and Senior Technical Assistant (T-4) in respect of KVKs of ICAR'
NOTIF_NO = 'F. No. 2(2)/2025-Exam'
NOTIF_DATE = '2026-11-11'

URL_MAIN_A = 'https://asrb.gov.in/UserDocs/__/__6dc859e6-6651-4187-b328-648e46bb5986_Notification%20of%20Centralized%20Examination2026%20for%20the%20posts%20of%20T3%20%20T4%20in%20ICAR.pdf'
URL_MAIN_B = 'https://asrb.gov.in/UserDocs/__/__3b2453ea-e7b2-4e40-85ed-406a5459a35b_NotificationofCentralizedExamination2026forthepostsofT3T4inICAR.pdf'
URL_EXT = 'https://asrb.gov.in/UserDocs/__/__9667ca70-b8b3-4269-88f2-6c495401f63d_doc01689820261217193516_.pdf'
URL_FISH = 'https://asrb.gov.in/UserDocs/__/__f9eea00c-087c-422a-a041-c02633da9658_Notification%20No%20FNo%20222025.pdf'
URL_SYL_EN = 'https://asrb.gov.in/asset/pdf/netSyllabus/T3T4%20Syllabus.pdf'
URL_SYL_HI = 'https://asrb.gov.in/asset/pdf/netSyllabus/Syllabus%20Hindi%20T3T4.pdf'
URL_TSD = 'https://www.icar.org.in/en/administration-0/technical-services-division'
URL_ASRB = 'https://asrb.gov.in/'
URL_2016_NOTICE = 'https://www.icar-crida.res.in/Recruit/T3%202016/t3%20preference%20notice_ASRB.pdf'
URL_2016_SCAN = 'https://drive.google.com/uc?export=download&id=0B3zPwhgA-u-ncWNKWlhjLUtXSjA'
URL_2016_AGRIDOTS = 'https://agridots.com/courses/exam-icar-ta-t3-t4/pdf/icar-ta-t3-2016-previous-year-question-paper.pdf'
URL_2016_NAARM = 'https://naarm.org.in/technical-assistant-t-3-examination-2016'

# ---------------------------------------------------------------- vacancies
# (group code, group name, T3 UR, OBC, SC, ST, EWS, T3 total, T4 UR, OBC, SC, ST, EWS, T4 total)
VAC = [
 ('A', 'Field/Farm Technician & Laboratory Technician (Agriculture)', 303, 149, 101, 47, 99, 699, 49, 9, 9, 2, 4, 73),
 ('B', 'Field/Farm Technician & Laboratory Technician (Animal Science)', 50, 31, 16, 6, 12, 115, 3, 3, 2, 0, 1, 9),
 ('C', 'Field/Farm Technician & Laboratory Technician (Fisheries Science)', 26, 21, 14, 15, 14, 90, 6, 1, 0, 0, 0, 7),
 ('D', 'Field/Farm Technician & Laboratory Technician (Social Science-Home Science/Community Science)', 3, 0, 1, 1, 0, 5, 2, 0, 0, 0, 0, 2),
 ('E', 'Workshop Staff (Civil Engineering)', 33, 11, 1, 0, 6, 51, 0, 0, 0, 0, 0, 0),
 ('F', 'Workshop Staff (Agricultural Engineering)', 17, 10, 5, 4, 6, 42, 0, 0, 0, 0, 0, 0),
 ('G', 'Workshop Staff (Electrical Engineering)', 14, 11, 2, 4, 4, 35, 0, 0, 0, 0, 0, 0),
 ('H', 'Workshop Staff (Electronics & Instrumentation Engineering)', 10, 6, 4, 2, 3, 25, 0, 0, 0, 0, 0, 0),
 ('I', 'Library/Information Science/Documentation Staff', 31, 13, 5, 5, 5, 59, 0, 0, 0, 0, 0, 0),
 ('J', 'Information Technology', 71, 29, 15, 7, 11, 133, 24, 12, 3, 4, 5, 48),
]
VAC_T3_TOTAL = 1254
VAC_T4_TOTAL = 139
VAC_GRAND_TOTAL = 1393

# Sub-cadre split (from Annexure-VII)
SUBVAC = [
 ('Field Farm Technician (Agriculture)', 'T-3 / T-4', 476, 47),
 ('Laboratory Technician (Agriculture)', 'T-3 / T-4', 223, 26),
 ('Field Farm Technician (Animal Science)', 'T-3 / T-4', 50, 1),
 ('Laboratory Technician (Animal Science)', 'T-3 / T-4', 65, 8),
 ('Field Farm Technician (Fisheries)', 'T-3 / T-4', 57, 0),
 ('Laboratory Technician (Fisheries)', 'T-3 / T-4', 33, 7),
 ('Field Farm Technician (Social Science-Home Science/Community Science)', 'T-3 / T-4', 2, 1),
 ('Laboratory Technician (Social Science-Home Science/Community Science)', 'T-3 / T-4', 3, 1),
 ('Workshop Staff (Civil Engineering)', 'T-3 only', 51, 0),
 ('Workshop Staff (Agricultural Engineering)', 'T-3 only', 42, 0),
 ('Workshop Staff (Electrical Engineering)', 'T-3 only', 35, 0),
 ('Workshop Staff (Electronics and Instrumentation Engineering)', 'T-3 only', 25, 0),
 ('Library/Information/Documentation Staff', 'T-3 only', 59, 0),
 ('Information Technology', 'T-3 only', 133, 48),
]

# ---------------------------------------------------------------- sources
# id, name, exam, doctype, publisher, url, pubdate, dl_date, verification, local (relative to REPO), status, notes, classification
SOURCES = [
 dict(id='SRC-01', name='Notification for Centralized Combined Examination-2026 for direct recruitment to the posts of Technical Assistant (T-3) in respect of ICAR Institutes and Senior Technical Assistant (T-4) in respect of KVKs of ICAR (F. No. 2(2)/2025-Exam dated 11.11.2026)',
      exam='T-3 & T-4 (Combined)', doctype='Notification', publisher='Agricultural Scientists Recruitment Board (ASRB)', url=URL_MAIN_A,
      pubdate='2026-11-11', dl='2026-12-20', verification='Verified (official ASRB PDF; text layer inspected)', local='01_OFFICIAL_NOTIFICATIONS/Combined_Notification/ASRB_2026_Notification_2026-11-11.pdf',
      status='Downloaded', notes='Main notification, 34 pages, complete with Annexures I-VIII, Appendices I-VI. Clean text layer. Original first copy preserved.', cls='Official'),
 dict(id='SRC-02', name='Notification for Centralized Combined Examination-2026 (home-page copy with cover/Hindi page, 35 pages)',
      exam='T-3 & T-4 (Combined)', doctype='Notification', publisher='Agricultural Scientists Recruitment Board (ASRB)', url=URL_MAIN_B,
      pubdate='2026-11-11', dl='2026-12-20', verification='Verified (official ASRB PDF; page count and text compared with SRC-01)', local='01_OFFICIAL_NOTIFICATIONS/Combined_Notification/ASRB_2026_Notification_2026-11-11_HomePageCopy_with_Cover.pdf',
      status='Downloaded', notes='Alternate copy of the same 11.11.2026 notification linked from the ASRB home page; retained as a separate version, not overwritten.', cls='Official'),
 dict(id='SRC-03', name='Notice F. No. 2(2)/2025-Exam (Pt-II) dated 17.12.2026 - last date of online form registration extended till 31.12.2026 (11:59 PM)',
      exam='T-3 & T-4 (Combined)', doctype='Notice / Extension', publisher='Agricultural Scientists Recruitment Board (ASRB)', url=URL_EXT,
      pubdate='2026-12-17', dl='2026-12-20', verification='Verified (official ASRB scanned PDF, visually read page by page)', local='01_OFFICIAL_NOTIFICATIONS/Recruitment_Updates/ASRB_2026_Notice_Application_Extension_2026-12-17.pdf',
      status='Downloaded', notes='Scanned notice (no text layer). Extends ONLY the last date of online form registration to 31.12.2026, 11:59 PM, in light of ICAR letter F.No. TS-19(06)/2024-Estt.IV (E-332924) dated 16.12.2026. Fee-payment and correction-window dates are not expressly restated.', cls='Official'),
 dict(id='SRC-04', name='Notice F. No. 7(31)/2026-Exam dated 18.12.2026 - provisional eligibility for Functional Group Field/Farm Technician and Laboratory Technician (Fisheries Science)',
      exam='T-3 & T-4 (Combined)', doctype='Notice / Eligibility clarification', publisher='Agricultural Scientists Recruitment Board (ASRB)', url=URL_FISH,
      pubdate='2026-12-18', dl='2026-12-20', verification='Verified (official ASRB PDF; text layer inspected)', local='01_OFFICIAL_NOTIFICATIONS/Recruitment_Updates/ASRB_2026_Notice_Fisheries_Eligibility_2026-12-18.pdf',
      status='Downloaded', notes='In compliance with Kerala High Court order dated 16.12.2026 in WP(C) No. 43825/2026, provisionally permits B.Sc. Aquaculture, B.Sc. Zoology, B.Sc. Industrial Fisheries and B.Sc. Zoology (Model 2 Aquaculture) to apply under the Fisheries Science functional group, subject to outcome of the case. Fees non-refundable.', cls='Official'),
 dict(id='SRC-05', name='Scheme & Syllabus for Technical Assistant (T-3), ICAR Institutes and Senior Technical Assistant (T-4), KVKs of ICAR (English) - ICAR OM F. No. TS-19(6)/2024-Estt.IV (E-332924) dated 28.09.2026',
      exam='T-3 & T-4 (Common)', doctype='Syllabus (English)', publisher='Indian Council of Agricultural Research (ICAR) / ASRB', url=URL_SYL_EN,
      pubdate='2026-09-28', dl='2026-12-20', verification='Verified (official ASRB PDF, 35 pages; visually checked headings and page structure)', local='03_OFFICIAL_SYLLABUS/English_Syllabus/T3T4_Syllabus_Official_English_2026.pdf',
      status='Downloaded', notes='Common scheme and syllabus for both posts. Annexure-I: scheme; Annexure-II: Preliminary syllabus (Paper-I) and Mains syllabus (Paper-II) for Functional Groups A-J. Also copied to 03/T3 and 03/T4 as the official syllabus applicable to each post.', cls='Official'),
 dict(id='SRC-06', name='Scheme & Syllabus for Technical Assistant (T-3) and Senior Technical Assistant (T-4) (Hindi) - dated 28.09.2026',
      exam='T-3 & T-4 (Common)', doctype='Syllabus (Hindi)', publisher='Indian Council of Agricultural Research (ICAR) / ASRB', url=URL_SYL_HI,
      pubdate='2026-09-28', dl='2026-12-20', verification='Verified (official ASRB PDF, 47 pages, downloaded; text layer is OCR of Devanagari and not used for transcription)', local='03_OFFICIAL_SYLLABUS/Hindi_Syllabus/T3T4_Syllabus_Official_Hindi_2026.pdf',
      status='Downloaded', notes='Hindi version. Download link is printed in the main notification. In case of discrepancy the English version is final (as per notification).', cls='Official'),
 dict(id='SRC-07', name='ASRB official website - home page and notice/exam links snapshot',
      exam='T-3 & T-4 (Combined)', doctype='Website snapshot (evidence)', publisher='Agricultural Scientists Recruitment Board (ASRB)', url=URL_ASRB,
      pubdate='2026-12-20 (snapshot)', dl='2026-12-20', verification='Verified (retrieved directly; parsed links list)', local='12_SOURCE_REGISTER/Evidence/ASRB_Home_Snapshot_2026-12-20.html',
      status='Downloaded', notes='Checked for newer T-3/T-4 notices (exam date, admit card, city intimation, shift, answer key, result). As on 20.12.2026 the notice board showed only the 18.12.2026 fisheries notice, 17.12.2026 extension notice, an ATC tender and other non-T3/T4 items. See also Evidence/ASRB_Links_Extract_2026-12-20.txt.', cls='Official'),
 dict(id='SRC-08', name='ICAR Technical Services Division page (records that the 28.09.2026 scheme and syllabus has been notified)',
      exam='T-3 & T-4 (Combined)', doctype='Website snapshot (evidence)', publisher='Indian Council of Agricultural Research (ICAR)', url=URL_TSD,
      pubdate='2026-12-20 (snapshot)', dl='2026-12-20', verification='Verified (retrieved directly; page text inspected)', local='12_SOURCE_REGISTER/Evidence/ICAR_Technical_Services_Division_2026-12-20.html',
      status='Downloaded', notes='Confirms ICAR TSD notified the scheme and syllabus dated 28.09.2026 for direct recruitment to T-3 and T-4.', cls='Official'),
 dict(id='SRC-09', name='ASRB Notice F.No. 9(1)/2016-Exam-I dated 02.06.2016 - Common Written Examination for Technical Assistant (T-3) in 52 ICAR Research Institutes to be held on 17.07.2016 (Sunday) 10:00 AM to 12:00 noon',
      exam='T-3 (Historical 2016)', doctype='Historical notice', publisher='ASRB (copy hosted by ICAR-CRIDA)', url=URL_2016_NOTICE,
      pubdate='2016-06-02', dl='2026-12-20', verification='Verified visual read (scanned official ASRB notice hosted on icar-crida.res.in; downloaded with -k due to expired TLS certificate on host)', local='05_PREVIOUS_YEAR_QUESTION_PAPERS/Related_ICAR_Examinations/ASRB_2016_Notice_T3_Common_Written_Exam_2016-06-02.pdf',
      status='Downloaded', notes='HISTORICAL REFERENCE ONLY. Establishes that the last ASRB-conducted common T-3 written exam was held on 17.07.2016, 10:00-12:00, a single 2-hour paper - a different scheme from the 2026 two-stage CBT. Not evidence of 2026 dates or pattern.', cls='Official - Historical'),
 dict(id='SRC-10', name='CCIITA-2016 Question Paper (Technical Assistant T-3 Examination, 2016) - scanned booklet, pages 1-18, with handwritten roll number and helpBIOTECH watermark',
      exam='T-3 (Historical 2016)', doctype='Previous-year question paper (scan)', publisher='Original examiner: ASRB; scan hosted by helpBIOTECH (Google Drive)', url=URL_2016_SCAN,
      pubdate='Exam held 2016-07-17; upload date not stated', dl='2026-12-20', verification='Unverified (unofficial-host scan; not downloaded from an ASRB/ICAR domain; paper year/title printed on booklet; visual sample checked)', local='05_PREVIOUS_YEAR_QUESTION_PAPERS/Combined_Examinations/T3_2016_CCIITA_Question_Paper_Scan_UnofficialHost.pdf',
      status='Downloaded', notes='HISTORICAL REFERENCE, classification A-equivalent (scan of official 2016 booklet) obtained via an unofficial host. 100 questions: Part I (GK 20, General English 20, Quantitative Aptitude 20, Agricultural Science 25) + Part II optional group 15 (Code 01 Agriculture, Code 02 Library Science, Code 03 Engineering/Workshop, Code 04 Hindi Translator). Old single-paper scheme, NOT the 2026 pattern. Pages 1-18 split from a 20-page scan; answer-key pages saved as SRC-11.', cls='A (Historical official paper scan, unverified host)'),
 dict(id='SRC-11', name='Answer Key of Technical Assistant (T-3) Examination, 2016 - Part I (signed, dated 02.08.2016; pages 19-20 of the scan)',
      exam='T-3 (Historical 2016)', doctype='Answer key (scan)', publisher='Original: ASRB; scan hosted by helpBIOTECH (Google Drive)', url=URL_2016_SCAN,
      pubdate='2016-08-02 (as written on key)', dl='2026-12-20', verification='Unverified (unofficial-host scan; not downloaded from an ASRB/ICAR domain; key carries ASRB signature and helpBIOTECH watermark)', local='06_OFFICIAL_ANSWER_KEYS/T3/ASRB_Official_Answer_Key_2016_T3_PartI_Scan_UnofficialHost.pdf',
      status='Downloaded', notes='HISTORICAL REFERENCE, classification B-equivalent (scan of signed Part-I answer key for 1-100, with Q10 marked B+D). Part II keys are in the question-paper booklet pages, not in this 2-page extract. Use only for practice; cannot be treated as a 2026 key.', cls='B (Historical official answer-key scan, unverified host)'),
 dict(id='SRC-12', name='ICAR Technical Assistant (T-3) Previous Year Question Paper 2016 with Answer Key - third-party clean reconstruction with explanations (130 questions; 18 pages)',
      exam='T-3 (Historical 2016)', doctype='Previous-year paper reconstruction', publisher='AgriDots (third party, not ASRB)', url=URL_2016_AGRIDOTS,
      pubdate='2026-12-14 (per search index)', dl='2026-12-20', verification='Unverified third-party reconstruction (content differs in wording/order from the scan; explanations are AgriDots original)', local='05_PREVIOUS_YEAR_QUESTION_PAPERS/Combined_Examinations/T3_2016_Paper_Reconstruction_With_Key_AgriDots_ThirdParty.pdf',
      status='Downloaded', notes='CLASSIFICATION D (coaching/third-party practice/reconstruction) - NOT an official paper. Used only as a secondary, convenience text source for indicative topic distribution, clearly separated from official documents. Not a 2026 paper.', cls='D (Third-party reconstruction)'),
 dict(id='SRC-13', name='NAARM page: Technical Assistant (T-3) Examination - 2016 (result/merit-list page for A.V. Operator, 17.07.2016)',
      exam='T-3 (Historical 2016)', doctype='Reference web page', publisher='ICAR-NAARM', url=URL_2016_NAARM,
      pubdate='Not stated', dl='Not downloaded (checked 2026-12-20)', verification='Link checked in search results; not downloaded', local='-',
      status='Link only', notes='HISTORICAL REFERENCE. Indicates the 17.07.2016 T-3 exam existed for individual institutes; not a question paper and not needed for the repository. Recorded for transparency.', cls='E (Related historical reference)'),
]

# ---------------------------------------------------------------- dates
DATES = [
 # event, T3 status/value, T4 status/value, source, notes
 ('Examination name', 'Centralized Combined Examination-2026 - Technical Assistant (T-3) in ICAR Institutes', 'Centralized Combined Examination-2026 - Senior Technical Assistant (T-4) in KVKs of ICAR', 'Notification 11.11.2026', 'Single combined notification and common examination.'),
 ('Notification number & date', 'F. No. 2(2)/2025-Exam dated 11.11.2026 - OFFICIALLY CONFIRMED', 'Same notification - OFFICIALLY CONFIRMED', 'SRC-01/SRC-02', 'No separate T-3 or T-4 notification was issued.'),
 ('Online application starts', '18.11.2026 - OFFICIALLY CONFIRMED', '18.11.2026 - OFFICIALLY CONFIRMED', 'Notification 11.11.2026', 'Common application form; candidate may choose T-3 only, T-4 only or both (one functional group only).'),
 ('Last date for online application', '31.12.2026, 11:59 PM - OFFICIALLY CONFIRMED (extended)', '31.12.2026, 11:59 PM - OFFICIALLY CONFIRMED (extended)', 'Notice 17.12.2026 (SRC-03)', 'Originally 17.12.2026, 11:59 PM; extended by notice dated 17.12.2026.'),
 ('Last date for online fee payment', 'Original: 17.12.2026, 11:59 PM. Post-extension date NOT EXPRESSLY RESTATED; check ASRB website (TENTATIVE / UNRESOLVED)', 'Same as T-3 (TENTATIVE / UNRESOLVED)', 'Notification 11.11.2026; notice 17.12.2026', 'The 17.12.2026 notice extends only "last date of online form registration"; it does not mention fee payment or correction. Do not assume.'),
 ('Application form correction window', 'Original: 18.12.2026 to 20.12.2026 (with correction fee). Not expressly restated in the 17.12.2026 notice (UNRESOLVED; check ASRB website)', 'Same as T-3 (UNRESOLVED)', 'Notification 11.11.2026; notice 17.12.2026', 'Correction window dates as originally notified.'),
 ('Preliminary CBT (Paper-I) schedule', 'February 2027 - TENTATIVE (exact date NOT ANNOUNCED)', 'February 2027 - TENTATIVE (exact date NOT ANNOUNCED)', 'Notification 11.11.2026 (footnote **)', 'Notification says exact date(s) will be announced in due course on ASRB website. Common paper for T-3 and T-4.'),
 ('Preliminary reporting time / gate closing / shift / start-end time', 'NOT ANNOUNCED', 'NOT ANNOUNCED', 'Notification 11.11.2026; ASRB website checked 20.12.2026', 'Admit card is the authoritative source once issued. Never assume a shift time.'),
 ('Mains CBT (Paper-II) date', 'NOT ANNOUNCED (to be announced in due course)', 'NOT ANNOUNCED (to be announced in due course)', 'Notification 11.11.2026', 'Functional-group specific paper; common date for both posts as notified.'),
 ('Mains reporting time / gate closing / shift / start-end time', 'NOT ANNOUNCED', 'NOT ANNOUNCED', 'Notification 11.11.2026', 'To be stated on the Mains admit card.'),
 ('Exam city intimation / centre allotment', 'NOT ANNOUNCED (tentative centre lists in Annexure-II and III only)', 'NOT ANNOUNCED (same tentative centre lists)', 'Notification 11.11.2026', 'Candidates opted for centres in application; actual allotment not yet published.'),
 ('Admit card (Admission Certificate) release date', 'NOT ANNOUNCED - notification only says "about one week prior to the date of examination"', 'NOT ANNOUNCED - same', 'Notification 11.11.2026 (Important Note xii)', 'Downloadable from asrb.gov.in only; no other mode.'),
 ('Preliminary answer keys (tentative/final)', 'NOT PUBLISHED - placed on ASRB website after the examination', 'Same', 'Notification 11.11.2026 (Annexure-VI)', 'Objections Rs. 50 per question, online only.'),
 ('Mains / final result', 'NOT PUBLISHED', 'NOT PUBLISHED', 'ASRB website checked 20.12.2026', 'No interview; selection based on Mains only.'),
 ('Syllabus OM date', '28.09.2026 - OFFICIALLY CONFIRMED', '28.09.2026 - OFFICIALLY CONFIRMED', 'SRC-05/SRC-06', 'Common scheme and syllabus for both posts.'),
]

# ---------------------------------------------------------------- pattern
PRELIMS_SECTIONS = [
 ('1', 'General Knowledge', '25', '25', '1 mark per question', 'Bilingual (English & Hindi)'),
 ('2', 'General English', '25', '25', '1 mark per question', 'English only (per scheme: questions in English & Hindi except General English)'),
 ('3', 'Quantitative Aptitude', '25', '25', '1 mark per question', 'Bilingual'),
 ('4', 'General Agriculture', '25', '25', '1 mark per question', 'Bilingual'),
 ('Total', 'Paper-I Preliminary (Qualifying Paper)', '100', '100', '1 hour (60 minutes); 0.25 negative per wrong answer', 'No rounding off of fractions of marks'),
]

QUALIFYING = [('Unreserved (UR)', '30%'), ('EWS / OBC', '25%'), ('SC / ST / PwBD', '20%')]

# sources of ambiguity / notes
AMBIGUITIES = [
 ('Mains negative marking wording',
  'The main notification (Annexure-IV / "Plan of Mains Examination", page 19) states: "1/3 marks (i.e. 1 marks) will be deducted for each wrong answer." The official syllabus OM (Annexure-I, page 2) states: "negative marking of 1 mark i.e 0.33%o per wrong answer".',
  'One-third of a question\'s 3 marks = 1 mark per wrong answer; the notification\'s parenthetical "(i.e. 1 marks)" is ambiguous/internally inconsistent with the syllabus OM wording. The tracker uses 1 mark (1/3 of 3 marks) per wrong answer. Candidates should follow any clarification issued by ASRB; if in doubt, avoid blind guessing.'),
 ('Fee payment and correction window after extension',
  'Notice dated 17.12.2026 extends only the "last date of online form registration" to 31.12.2026, 11:59 PM. It does not restate the fee-payment last date (originally 17.12.2026) or the correction window (originally 18-20.12.2026).',
  'Treat the post-extension fee/correction dates as UNRESOLVED and check the ASRB website / application portal. Do not rely on the original dates for fee payment.'),
 ('Full-marks decimal in syllabus OM',
  'The English syllabus Annexure-I item B(iv) reads "1 mark i.e 0.33%o per wrong answer" (OCR: 0.33 per wrong answer).',
  'Read as one-third (0.33) of the question\'s 3 marks, i.e. 1 mark. This equals the notification\'s "1/3 marks" deduction.'),
 ('Tie-break wording',
  'Notification says tie in "aggregate marks {marks in Mains Examination}" is resolved by (a) more Preliminary marks, (b) more Section 3 Quantitative Aptitude marks of Preliminary, (c) older age.',
  'Mains aggregate marks are the primary ranking basis; the listed criteria apply when those aggregate marks are equal.'),
]

EXAM_DAY = [
 ('Admit card / Admission Certificate', 'Downloadable from https://www.asrb.gov.in only, about one week prior to the examination. No other form of communication will be used. Check it carefully for discrepancies and e-mail t3t42026@asrb.gov.in.'),
 ('Documents to carry', 'Admission Certificate, the ORIGINAL Photo Identity Card uploaded in the online application form (Aadhaar / Voter ID / PAN / Passport / Driving Licence / any other State or Central Government photo ID), and TWO passport-size coloured photographs. Candidates without the original uploaded photo ID and photographs will not be allowed to sit the examination.'),
 ('Permitted / prohibited items', 'Smart mobile phones, pagers, smart devices, any other communication device or electronic gadget are absolutely prohibited in the examination centre premises; infringement can lead to disqualification. The Board does not assure safe keeping of valuables. (The notification does not publish a detailed permitted-items list such as pens/calculators in the main notice; follow the admit card / exam-day instructions when released.)'),
 ('Scribe and compensatory time (PwBD)', 'Scribe facility for blind, locomotor disability (both arms affected) and cerebral palsy on production of original PwBD certificate, with prior request at least 10 days before the exam to t3t42026@asrb.gov.in; compensatory time of 20 minutes per hour. Other benchmark disability categories may be allowed a scribe on production of original PwBD certificate and CMO/Civil Surgeon/Medical Superintendent certificate as per Appendix I & II of MSJE OM dated 10.08.2022. Not admissible to other PwBD candidates not covered.'),
 ('Unfair means', 'Impersonation, fabricated/tampered documents, false statements, unfair means or misconduct can lead to criminal prosecution, debarment and disciplinary action.'),
 ('Exam mode and answers', 'Computer Based Test (CBT) only at designated centres. Answers are to be registered on the computer itself during the examination.'),
 ('Biometric verification', 'The notification text does not separately describe biometric verification requirements. It provides for verification of photograph, signature and original photo ID. Any fingerprint/biometric capture at the venue will be as per the admit card and venue instructions - NOT ANNOUNCED in the notice as on 20.12.2026.'),
 ('No re-evaluation', 'No provision for re-evaluation of responses; no correspondence entertained.'),
 ('Contact', 'Ph. 011-25846166 / 25848172 (Extn. 314), 09:30-17:00 hrs Monday-Friday (except gazetted holidays); e-mail t3t42026@asrb.gov.in.'),
]
