# -*- coding: utf-8 -*-
"""Generate 12_SOURCE_REGISTER: Verified_Sources.xlsx, Download_Register.xlsx, Missing_Documents.xlsx, Update_History.xlsx + Evidence copies."""
import os, sys, io, json, hashlib, shutil, datetime
sys.path.insert(0, os.path.dirname(__file__))
from openpyxl import Workbook
import pymupdf
from data_official import *

T12 = os.path.join(REPO, '12_SOURCE_REGISTER')
EV = os.path.join(T12, 'Evidence')
os.makedirs(EV, exist_ok=True)
NAVY = '12355B'; LIGHT = 'EEF3F8'; CALC = 'EAF1E6'; AMBER = 'FFF4D6'
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
thin = Side(style='thin', color='C9D3DE'); BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
HFONT = Font(name='Calibri', bold=True, color='FFFFFF', size=10); HFILL = PatternFill('solid', fgColor=NAVY)
TFONT = Font(name='Calibri', bold=True, color=NAVY, size=14); NFONT = Font(name='Calibri', italic=True, color='5A6470', size=9)
BFONT = Font(name='Calibri', size=10); WRAP = Alignment(wrap_text=True, vertical='top'); CENTER = Alignment(horizontal='center', vertical='center', wrap_text=True)

def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def pdf_pages(p):
    try:
        d = pymupdf.open(p); n = d.page_count; d.close(); return n
    except Exception:
        return None

def new_wb():
    wb = Workbook(); wb.remove(wb.active); return wb

def sheet(wb, name, title, note, cols, widths, rows, center_cols=(), row_height=None):
    ws = wb.create_sheet(name)
    ws['A1'] = title; ws['A1'].font = TFONT
    n = len(cols)
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=min(n, 8))
    ws['A2'] = note; ws['A2'].font = NFONT; ws['A2'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=min(n, 8)); ws.row_dimensions[2].height = 40
    for i, c in enumerate(cols, 1):
        cell = ws.cell(row=4, column=i, value=c); cell.font = HFONT; cell.fill = HFILL; cell.alignment = CENTER; cell.border = BORDER
        ws.column_dimensions[get_column_letter(i)].width = widths[i - 1]
    ws.row_dimensions[4].height = 32
    for ri, row in enumerate(rows):
        for ci, v in enumerate(row, 1):
            cell = ws.cell(row=5 + ri, column=ci, value=v)
            cell.font = BFONT; cell.border = BORDER
            cell.alignment = CENTER if ci in center_cols else WRAP
        if row_height:
            ws.row_dimensions[5 + ri].height = row_height
    ws.freeze_panes = 'A5'
    ws.auto_filter.ref = 'A4:%s%d' % (get_column_letter(n), 4 + len(rows))
    return ws

# ============================================================ Verified_Sources.xlsx
wb = new_wb()
rows = []
for s in SOURCES:
    rows.append((s['id'], s['name'], s['exam'], s['doctype'], s['publisher'], s['url'], s['pubdate'], s['dl'], s['verification'], s['local'], s['status'], s['cls'], s['notes']))

rows.append(('SRC-14', 'Addendum Notice dated 23.12.2026 - amendment of educational qualification and extension of the last date of online application for the Centralized Combined Examination-2026 (T-3 & T-4)', 'T-3 & T-4 (Combined)', 'Notice / Addendum', 'Agricultural Scientists Recruitment Board (ASRB)', 'https://asrb.gov.in/UserDocs/__/__94cc1171-fe8d-4ad1-8ff6-993f8a058ee4_ASRB%20Addendum%20Notice%2023%2012%202026_.pdf', '2026-12-23', '2026-12-23', 'Unverified (scanned PDF, no text layer; downloaded 23.12.2026; body not yet read - visual read required)', '01_OFFICIAL_NOTIFICATIONS/Recruitment_Updates/ASRB_2026_Addendum_Educational_Qualification_Application_Extension_2026-12-23.pdf', 'Downloaded', 'Official - pending verification', 'NEW notice found on the ASRB home page on 23 Dec 2026 (title from the notice-board link, in Hindi). It amends the educational qualification and extends the online-application last date. The PDF is a single scanned page with no text layer; a high-resolution PNG is saved in 12_SOURCE_REGISTER/Evidence/ for manual reading. Its effect on eligibility, application last date and syllabus must be verified against the PDF text before updating other documents. Preserve the earlier 17.12.2026 and 18.12.2026 notices (not overwritten).'))
cols = ['Document ID', 'Document name (exact title)', 'Examination', 'Document type', 'Publisher / original source', 'Official URL (original)', 'Publication date', 'Download date', 'Verification', 'Local filename (relative to repository root)', 'Status', 'Reliability classification', 'Notes']
widths = [9, 50, 14, 18, 26, 50, 14, 11, 34, 52, 12, 24, 60]
ws = sheet(wb, 'Verified Sources', 'VERIFIED SOURCES REGISTER - ICAR-ASRB Centralized Combined Examination 2026 (T-3 & T-4)',
           'Research cut-off 20 December 2026. Source status labels: OFFICIALLY CONFIRMED / TENTATIVE / NOT ANNOUNCED / HISTORICAL REFERENCE. Verification: "Verified" = retrieved from the official ASRB/ICAR domain (or direct official website) and inspected; "Unverified" = unofficial host or third-party reconstruction. Only SRC-01 to SRC-06, SRC-08 and the historical ASRB notice SRC-09 are official documents; SRC-07 is an evidence snapshot. Rows are limited to the 13 researched sources; all other files in the repository are generated deliverables and are listed in Download_Register.xlsx ("Generated Deliverables").',
           cols, widths, rows)
# highlight unofficial rows amber
for ri, s in enumerate(SOURCES):
    if s['verification'].startswith('Unverified') or s['status'] != 'Downloaded':
        for ci in range(1, len(cols) + 1):
            ws.cell(row=5 + ri, column=ci).fill = PatternFill('solid', fgColor=AMBER)

sheet(wb, 'Status Labels', 'STATUS AND CLASSIFICATION LABELS USED THROUGHOUT THE REPOSITORY',
      'These definitions are applied consistently in every folder, report and tracker.',
      ['Label', 'Meaning in this repository'], [26, 120], [
 ('OFFICIALLY CONFIRMED', 'Stated expressly in an official ASRB/ICAR document that was downloaded and verified (with document date and source).'),
 ('TENTATIVE', 'Officially indicated only as an approximate period or subject to confirmation (e.g. Preliminary CBT in February 2027; exact date to be announced).'),
 ('NOT ANNOUNCED', 'Not published by ASRB/ICAR as on the research cut-off (20 December 2026). Never to be filled with guesswork.'),
 ('HISTORICAL REFERENCE', 'Older official or third-party material (here the 2016 T-3 examination) retained for context only; it does not describe the 2026 examination scheme.'),
 ('A-equivalent (official paper scan)', 'Scan of an official ASRB question booklet, obtained from an unofficial host (2016 T-3 CCIITA paper).'),
 ('B-equivalent (official key scan)', 'Scan of a signed official ASRB answer key, obtained from an unofficial host (2016 Part-I key).'),
 ('D (third-party reconstruction)', 'Clean third-party reconstruction or coaching practice paper with own key - NOT official, NOT a PYQ.'),
 ('ORIGINAL AI-GENERATED PRACTICE', 'Questions, notes, mocks and plans written for this repository by AI. Not official, not PYQs, not copied from paid/coaching material.'),
 ('OWN TARGET (not official)', 'Aspirational practice target set in the plan (e.g. 90%+); not an official cut-off and not a guarantee.'),
])

sheet(wb, 'Ambiguities', 'OFFICIAL WORDING AMBIGUITIES AND HOW THEY ARE HANDLED',
      'Recorded so that nothing is silently resolved. Follow any ASRB clarification/corrigendum when issued.',
      ['ID', 'Topic', 'Official wording (as published)', 'Interpretation used in this repository', 'Risk / action'], [8, 26, 60, 54, 40], [
 ('AMB-01', 'Mains negative marking', 'Notification (11.11.2026): "1/3 marks (i.e. 1 marks) will be deducted for each wrong answer". Syllabus OM (28.09.2026) Annexure-I: "1 mark i.e 0.33%o per wrong answer".', 'One-third of the 3 marks = 1 mark per wrong answer. All practice sets and tracker formulas use 1 mark per wrong answer.', 'If ASRB issues a clarification, follow it. Ask ASRB in writing if it affects your strategy.'),
 ('AMB-02', 'Fee-payment last date after extension', '17.12.2026 notice extends "last date of online form registration" to 31.12.2026, 11:59 PM; fee payment and correction window are not restated.', 'Treated as UNRESOLVED. Do not assume the fee-payment date moved.', 'Check asrb.gov.in / the application portal before paying.'),
 ('AMB-03', 'Correction window after extension', 'Notification: correction window 18.12.2026-20.12.2026 with correction fee. Not mentioned in the 17.12.2026 extension notice.', 'Treated as UNRESOLVED after the extension.', 'Check asrb.gov.in for a fresh correction-window notice.'),
 ('AMB-04', 'Tie-breaking', 'Notification: tie resolved by candidate older in age, then alphabetically.', 'Recorded as notified; no other assumption.', 'None.'),
 ('AMB-05', '2016 Q10 answer key', '2016 Part-I key marks Q10 as "B+D" (both options).', 'Recorded as printed; counted as correct for either B or D in the 2016 historical map.', 'None - historical only.'),
 ('AMB-06', 'Which 2016 paper is the real one', 'The helpBIOTECH scan (bilingual ASRB booklet) and the AgriDots PDF both claim to be T-3 2016, but their question sets differ.', 'The scan of the official booklet is the primary historical source (A-equivalent); AgriDots is classification D and excluded from all frequency counts.', 'Do not cite AgriDots as an official PYQ.'),
])

sheet(wb, 'Verification Method', 'HOW SOURCES WERE VERIFIED',
      'Research cut-off 20 December 2026. Direct HTTP retrieval; the Chrome browser extension was installed at the user\'s request but remained paired-offline, so verification used direct HTTP plus PyMuPDF text extraction and page-image visual checks.',
      ['Check', 'Method', 'Result'], [34, 70, 50], [
 ('Official domain', 'URL host is asrb.gov.in / icar.org.in (or an ICAR institute for a historical notice)', 'SRC-01 to SRC-09 yes'),
 ('File opens as PDF', 'PyMuPDF open + page count + first-page text', 'All downloaded PDFs passed'),
 ('Text layer', 'PyMuPDF text extraction; visual page render for scanned notices', 'Scanned notices (SRC-03, SRC-09, SRC-10, SRC-11) were read visually from rendered pages'),
 ('Consistency', 'Dates and numbers cross-checked between notification, notices, syllabus and website notice board', 'Consistent as on 20.12.2026'),
 ('Unofficial-host items', 'Not from an official domain', 'SRC-10, SRC-11 (helpBIOTECH scan on Google Drive) and SRC-12 (AgriDots) are flagged Unverified and classified'),
 ('Checksums', 'SHA-256 recorded for every downloaded artifact', 'See Download_Register.xlsx'),
 ('Broken / failed attempts', 'Non-PDF responses and irrelevant items recorded, not saved as documents', 'See Download_Register.xlsx ("Download Attempts")'),
 ('Browser connection', 'Chrome browse extension installed via official script', 'Paired-offline on 20.12.2026; not used for verification'),
])
wb.save(os.path.join(T12, 'Verified_Sources.xlsx'))
print('Verified_Sources.xlsx saved')

# ============================================================ Evidence copies
for src, dst in ((os.path.join(ROOT, '_research', 'asrb_home.html'), os.path.join(EV, 'ASRB_Home_Snapshot_2026-12-20.html')),
                 (os.path.join(ROOT, '_research', 'asrb_links.txt'), os.path.join(EV, 'ASRB_Links_Extract_2026-12-20.txt')),
                 (os.path.join(ROOT, '_research', 'icar_tsd.html'), os.path.join(EV, 'ICAR_Technical_Services_Division_2026-12-20.html'))):
    if os.path.exists(src):
        shutil.copyfile(src, dst)
    else:
        print('WARN evidence source missing', src)
io.open(os.path.join(EV, 'README.md'), 'w', encoding='utf-8', newline='\n').write('''# Evidence Snapshots (12_SOURCE_REGISTER/Evidence)

These files are raw snapshots/ extracts taken on **20 December 2026** and are kept as evidence for the "as on" statements in the registers and reports. They are not official documents and are not needed for study.

| File | What it is | Source |
|---|---|---|
| `ASRB_Home_Snapshot_2026-12-20.html` | Raw HTML of the ASRB home page (notice board links) | https://asrb.gov.in/ |
| `ASRB_Links_Extract_2026-12-20.txt` | Parsed list of all links on the ASRB home page, used to confirm no newer T-3/T-4 notice | https://asrb.gov.in/ |
| `ICAR_Technical_Services_Division_2026-12-20.html` | Raw HTML of the ICAR Technical Services Division page | https://www.icar.org.in/en/administration-0/technical-services-division |

**Result of the check:** as on 20.12.2026 the ASRB notice board showed the 18.12.2026 Fisheries eligibility notice, the 17.12.2026 application-extension notice, an ATC tender and unrelated items. No examination date, admit card, city intimation, shift timing, answer key or result for the 2026 T-3/T-4 examination was published. No corrigendum to the 11.11.2026 notification was found.
''')

# ============================================================ Download_Register.xlsx
INCOMING = os.path.join(ROOT, '_research', 'incoming')
attempts = [
 ('DL-01', 'asrb_notif_66.pdf', SOURCES[0]['url'], 'GET (requests, official ASRB host)', 2026-12-20 and '2026-12-20', 'Saved - SRC-01', '01_OFFICIAL_NOTIFICATIONS/Combined_Notification/ASRB_2026_Notification_2026-11-11.pdf', 'Main notification; 34 pages; clean text layer.'),
 ('DL-02', 'asrb_notif_3b.pdf', SOURCES[1]['url'], 'GET (requests, official ASRB host)', '2026-12-20', 'Saved - SRC-02', '01_OFFICIAL_NOTIFICATIONS/Combined_Notification/ASRB_2026_Notification_2026-11-11_HomePageCopy_with_Cover.pdf', 'Home-page copy of the same notification with cover/Hindi page; 35 pages; preserved as a separate version.'),
 ('DL-03', 'asrb_doc_9667.pdf', SOURCES[2]['url'], 'GET (requests, official ASRB host)', '2026-12-20', 'Saved - SRC-03', '01_OFFICIAL_NOTIFICATIONS/Recruitment_Updates/ASRB_2026_Notice_Application_Extension_2026-12-17.pdf', 'Scanned notice; application extension to 31.12.2026.'),
 ('DL-04', 'asrb_notif_f9.pdf', SOURCES[3]['url'], 'GET (requests, official ASRB host)', '2026-12-20', 'Saved - SRC-04', '01_OFFICIAL_NOTIFICATIONS/Recruitment_Updates/ASRB_2026_Notice_Fisheries_Eligibility_2026-12-18.pdf', 'Fisheries provisional eligibility notice.'),
 ('DL-05', 'T3T4_Syllabus_English.pdf', SOURCES[4]['url'], 'GET (requests, official ASRB host)', '2026-12-20', 'Saved - SRC-05', '03_OFFICIAL_SYLLABUS/English_Syllabus/T3T4_Syllabus_Official_English_2026.pdf', 'Official English syllabus OM dated 28.09.2026; also copied into T3/ and T4/ folders under the naming convention.'),
 ('DL-06', 'T3T4_Syllabus_Hindi.pdf', SOURCES[5]['url'], 'GET (requests, official ASRB host)', '2026-12-20', 'Saved - SRC-06', '03_OFFICIAL_SYLLABUS/Hindi_Syllabus/T3T4_Syllabus_Official_Hindi_2026.pdf', 'Official Hindi syllabus.'),
 ('DL-07', 'crida_t3_2016_notice.pdf', SOURCES[8]['url'], 'GET with curl -k (host TLS certificate expired; ICAR-CRIDA)', '2026-12-20', 'Saved - SRC-09 (historical)', '05_PREVIOUS_YEAR_QUESTION_PAPERS/Related_ICAR_Examinations/ASRB_2016_Notice_T3_Common_Written_Exam_2016-06-02.pdf', 'Historical 2016 ASRB notice hosted by ICAR-CRIDA.'),
 ('DL-08', 'helpbiotech_t3_2016_paper_keys.pdf', SOURCES[9]['url'], 'GET (Google Drive direct download; unofficial host)', '2026-12-20', 'Saved and split - SRC-10 + SRC-11 (historical)', '05_PREVIOUS_YEAR_QUESTION_PAPERS/Combined_Examinations/T3_2016_CCIITA_Question_Paper_Scan_UnofficialHost.pdf + 06_OFFICIAL_ANSWER_KEYS/T3/ASRB_Official_Answer_Key_2016_T3_PartI_Scan_UnofficialHost.pdf', '20-page scan: pages 1-18 = bilingual CCIITA-2016 booklet; pages 19-20 = signed Part-I answer key dated 02.08.2016. Both extracted with PyMuPDF and saved separately; original kept in _research/incoming.'),
 ('DL-09', 'agridots_t3_2016.pdf', SOURCES[11]['url'], 'GET (requests, third-party site)', '2026-12-20', 'Saved - SRC-12 (classification D)', '05_PREVIOUS_YEAR_QUESTION_PAPERS/Combined_Examinations/T3_2016_Paper_Reconstruction_With_Key_AgriDots_ThirdParty.pdf', 'Third-party reconstruction, different question set from the official scan; not an official PYQ.'),
 ('DL-10', 'asrb_notif_3b_alt.pdf', SOURCES[1]['url'], 'GET (alternate link attempt)', '2026-12-20', 'Rejected - error page masquerading as PDF (1 page, text "Something went wrong")', '-', 'Not saved as a document; the valid SRC-02 copy was saved from the working link (DL-02).'),
 ('DL-11', 'asrb_atc.pdf', 'https://asrb.gov.in/ (notice board link)', 'GET (official ASRB host)', '2026-12-20', 'Not relevant - not saved', '-', 'ASRB Agricultural Technology Core (ATC) tender/notification, not a T-3/T-4 recruitment document; checked and excluded so that only relevant material is kept.'),
 ('DL-12', 'jagran_t3_2016.pdf', 'Third-party news/education site link', 'GET (third-party site)', '2026-12-20', 'Rejected - returned a "Home" web page, not a question paper', '-', 'Not a usable document; not saved.'),
 ('DL-13', 'asrb_home.html / asrb_links.txt', 'https://asrb.gov.in/', 'GET (official ASRB host)', '2026-12-20', 'Saved - Evidence snapshot', '12_SOURCE_REGISTER/Evidence/ASRB_Home_Snapshot_2026-12-20.html + ASRB_Links_Extract_2026-12-20.txt', 'Used to confirm no newer T-3/T-4 notice (date, admit card, city, key, result).'),
 ('DL-14', 'icar_tsd.html', 'https://www.icar.org.in/en/administration-0/technical-services-division', 'GET (official ICAR host)', '2026-12-20', 'Saved - Evidence snapshot', '12_SOURCE_REGISTER/Evidence/ICAR_Technical_Services_Division_2026-12-20.html', 'Confirms ICAR TSD notified the 28.09.2026 scheme and syllabus.'),
 ('DL-15 (link only)', '-', SOURCES[12]['url'], 'Link checked in search results; not downloaded', '2026-12-20', 'Link only - SRC-13', '-', 'NAARM historical page; not a question paper; no document saved.'),
 ('DL-16', 'asrb_addendum_23dec2026.pdf', 'https://asrb.gov.in/UserDocs/__/__94cc1171-fe8d-4ad1-8ff6-993f8a058ee4_ASRB%20Addendum%20Notice%2023%2012%202026_.pdf', 'GET (requests, official ASRB host)', '2026-12-23', 'Saved - SRC-14 (scanned; text not extractable locally)', '01_OFFICIAL_NOTIFICATIONS/Recruitment_Updates/ASRB_2026_Addendum_Educational_Qualification_Application_Extension_2026-12-23.pdf', 'NEW notice found on the ASRB home page on 23.12.2026. Single scanned page, no text layer; high-res PNG saved in Evidence/. Title (from notice-board link): amendment of educational qualification and extension of the online application last date for the T-3/T-4 Centralized Combined Examination-2026. Body must be read visually before updating eligibility/application-date facts.'),
]
wb = new_wb()
def dl_rows():
    out = []
    for a in attempts:
        out.append(a)
    return out
ws = sheet(wb, 'Download Attempts', 'DOWNLOAD REGISTER - ALL RETRIEVAL ATTEMPTS (research date 20 December 2026)',
           'Every download attempt is recorded, including rejected, duplicate and irrelevant ones. "Saved - SRC-n" items exist in the repository and were validated for page count / size; see the "Downloaded Files" sheet for checksums.',
           ['Attempt ID', 'Downloaded as (working file)', 'URL requested', 'Method / host', 'Download date', 'Result', 'Final saved location (relative to repository root)', 'Notes'],
           [12, 30, 54, 34, 12, 40, 60, 60], dl_rows())
for ri, a in enumerate(attempts):
    if a[5].startswith('Rejected') or a[5].startswith('Not relevant') or a[5].startswith('Link only'):
        for ci in range(1, 9):
            ws.cell(row=5 + ri, column=ci).fill = PatternFill('solid', fgColor=AMBER)

# downloaded files = SOURCES with local file that exists + evidence files
drows = []
k = 1
for s in SOURCES:
    if s['status'] != 'Downloaded':
        continue
    lp = os.path.join(REPO, s['local'].replace('/', os.sep))
    if os.path.exists(lp):
        ext = os.path.splitext(lp)[1].lower()
        pages = pdf_pages(lp) if ext == '.pdf' else None
        drows.append((s['id'], s['local'].split('/')[-1], s['doctype'], s['local'], os.path.getsize(lp), pages if pages is not None else 'n/a', 'PDF opens (PyMuPDF)' if ext == '.pdf' else 'Text/HTML file present', sha256(lp), s['dl'], s['verification'], s['cls']))
lp14 = os.path.join(REPO, '01_OFFICIAL_NOTIFICATIONS', 'Recruitment_Updates', 'ASRB_2026_Addendum_Educational_Qualification_Application_Extension_2026-12-23.pdf')
if os.path.exists(lp14):
    drows.append(('SRC-14', 'ASRB_2026_Addendum_Educational_Qualification_Application_Extension_2026-12-23.pdf', 'Notice / Addendum (scanned)', '01_OFFICIAL_NOTIFICATIONS/Recruitment_Updates/ASRB_2026_Addendum_Educational_Qualification_Application_Extension_2026-12-23.pdf', os.path.getsize(lp14), (pdf_pages(lp14) if pdf_pages(lp14) else 'scan (1 page, no text layer)'), 'Scanned PDF; visual read required (no text layer)', sha256(lp14), '2026-12-23', 'Unverified - scanned, body not yet read', 'Official - pending verification'))
png14 = os.path.join(EV, 'ASRB_Addendum_Notice_2026-12-23_p1.png')
if os.path.exists(png14):
    drows.append(('EV-ADD', 'ASRB_Addendum_Notice_2026-12-23_p1.png', 'Scanned notice image (evidence)', '12_SOURCE_REGISTER/Evidence/ASRB_Addendum_Notice_2026-12-23_p1.png', os.path.getsize(png14), 'n/a', 'Evidence image (manual read)', sha256(png14), '2026-12-23', 'Evidence', 'Evidence'))

for root, dirs, files in os.walk(EV):
    for f in sorted(files):
        if f == 'README.md':
            continue
        p = os.path.join(root, f)
        rel = os.path.relpath(p, REPO).replace(os.sep, '/')
        drows.append(('EV-%02d' % (len(drows) + 1), f, 'Website snapshot (evidence)', rel, os.path.getsize(p), 'n/a', 'Evidence file present', sha256(p), '2026-12-20', 'Evidence (not a source document itself)', 'Evidence'))
sheet(wb, 'Downloaded Files', 'DOWNLOADED FILES - CHECKSUMS AND OPEN-CHECK RESULTS',
      'Only files that physically exist in the repository are listed. PDFs were opened with PyMuPDF and their page count recorded. SHA-256 lets you re-verify the exact bytes.',
      ['Source ID', 'Saved filename', 'Document type', 'Path relative to repository root', 'Size (bytes)', 'Pages', 'Open check', 'SHA-256', 'Download date', 'Verification', 'Classification'],
      [9, 56, 24, 66, 12, 8, 24, 66, 12, 40, 26], drows, center_cols=(5, 6, 9))

# generated deliverables (walk repository)
FOLDER_DESC = {
 '01_OFFICIAL_NOTIFICATIONS': 'Official notices (downloaded) and README notes',
 '02_EXAM_DATES_AND_TIMINGS': 'Status of exam dates, timings, admit card, city intimation (generated, from official notices)',
 '03_OFFICIAL_SYLLABUS': 'Official syllabus (downloaded) + clean/searchable derived copies, T-3/T-4 compilations (generated)',
 '04_EXAM_PATTERN_AND_MARKING': 'Pattern, marking, qualifying and comparison documents (generated)',
 '05_PREVIOUS_YEAR_QUESTION_PAPERS': 'Historical 2016 papers + README notes (downloads + generated notes)',
 '06_OFFICIAL_ANSWER_KEYS': 'Historical 2016 answer key + README notes (downloads + generated notes)',
 '07_PYQ_ANALYSIS': 'Analysis of the 2016 official-scan paper only (generated, HISTORICAL REFERENCE)',
 '08_STUDY_MATERIAL': 'Original AI-assisted study notes, technical compendiums, revision notes (generated, NOT official)',
 '09_PRACTICE_QUESTIONS': 'Original AI-generated practice MCQs, mock tests, explanations (generated, NOT official, NOT PYQs)',
 '10_30_DAY_STUDY_PLAN': 'Original AI-assisted 30-day plans and strategy documents (generated, NOT official)',
 '11_TRACKERS_AND_DASHBOARD': 'Excel trackers with live formulas (generated, blank for your own data)',
 '12_SOURCE_REGISTER': 'Source registers, evidence snapshots (generated / evidence)',
 '13_FINAL_REPORT': 'Final guide and report PDFs (generated, AI-assisted)',
}
official_locals = set(s['local'] for s in SOURCES if s['status'] == 'Downloaded')
grows = []
for root, dirs, files in os.walk(REPO):
    dirs.sort()
    for f in sorted(files):
        p = os.path.join(root, f)
        rel = os.path.relpath(p, REPO).replace(os.sep, '/')
        if rel == '12_SOURCE_REGISTER/Download_Register.xlsx':
            origin = 'Generated by this repository (AI-assisted) - register'
        elif rel in official_locals:
            s = [x for x in SOURCES if x['local'] == rel][0]
            origin = 'Official document (downloaded; see %s)' % s['id']
        elif rel.startswith('12_SOURCE_REGISTER/Evidence/'):
            origin = 'Evidence snapshot (web capture, not official document)'
        elif rel.startswith('05_PREVIOUS_YEAR_QUESTION_PAPERS/') and rel.endswith('.pdf'):
            origin = 'Historical 2016 scan/third-party reconstruction (see SRC-10 / SRC-12) - NOT 2026'
        elif rel.startswith('06_OFFICIAL_ANSWER_KEYS/') and rel.endswith('.pdf'):
            origin = 'Historical 2016 answer-key scan (see SRC-11) - NOT 2026'
        else:
            origin = 'Generated by this repository (AI-assisted) - NOT official'
        top = rel.split('/')[0]
        grows.append((rel, top, os.path.splitext(f)[1].lower().lstrip('.') or 'none', os.path.getsize(p), origin, FOLDER_DESC.get(top, 'Root file')))
sheet(wb, 'Generated Deliverables', 'GENERATED DELIVERABLES AND COMPLETE FILE INVENTORY (every file in the repository)',
      'Lists every file present at the time this register was built, with its origin. Anything marked AI-assisted / generated is NOT an official ASRB/ICAR publication. Official downloads are cross-referenced to Verified_Sources.xlsx.',
      ['Relative path', 'Top-level folder', 'Type', 'Size (bytes)', 'Origin', 'Folder purpose'], [76, 30, 7, 12, 56, 70], grows, center_cols=(3, 4))
wb.save(os.path.join(T12, 'Download_Register.xlsx'))
print('Download_Register.xlsx saved; downloaded files', len(drows), 'inventory files', len(grows))

# ============================================================ Missing_Documents.xlsx
wb = new_wb()
miss = [
 ('MIS-01', 'Exact date of the Preliminary CBT (Paper-I)', 'T-3 & T-4', 'Exam schedule', 'NOT ANNOUNCED', 'Notification dated 11.11.2026 gives only "February 2027" (tentative); exact date(s) to be announced in due course.', 'ASRB website (notice board / Candidate Corner)', 'Check asrb.gov.in at least weekly and daily from mid-January 2027; update 02_EXAM_DATES_AND_TIMINGS and this register.', '20-12-2026', 'High'),
 ('MIS-02', 'Date of the Mains CBT (Paper-II)', 'T-3 & T-4', 'Exam schedule', 'NOT ANNOUNCED', 'To be announced in due course (notification).', 'ASRB website', 'Track after the Prelims result.', '20-12-2026', 'High'),
 ('MIS-03', 'Reporting time, gate-closing time and shift/paper timings (Prelims and Mains)', 'T-3 & T-4', 'Exam-day logistics', 'NOT ANNOUNCED', 'Not stated in the notification; the admit card is authoritative.', 'Admit card (downloadable from asrb.gov.in only)', 'Read the admit card immediately on release; update 02 and the exam-day strategy.', '20-12-2026', 'High'),
 ('MIS-04', 'Exam city / centre intimation and allotment', 'T-3 & T-4', 'Exam-day logistics', 'NOT ANNOUNCED', 'Only tentative centre lists are printed in the notification (Annexure-II/III); actual allotment not published.', 'ASRB website / admit card', 'Check the application portal and email/SMS; update the register when published.', '20-12-2026', 'Medium'),
 ('MIS-05', 'Admit card (Admission Certificate) release date and link', 'T-3 & T-4', 'Admit card', 'NOT ANNOUNCED', 'Notification only says it will be available on asrb.gov.in "about one week prior to the date of examination".', 'asrb.gov.in only', 'Download and verify on release; never use third-party admit-card links.', '20-12-2026', 'High'),
 ('MIS-06', 'Fee-payment last date after the 17.12.2026 extension', 'T-3 & T-4', 'Application process', 'NOT ANNOUNCED (unresolved)', 'The 17.12.2026 notice extends only the "last date of online form registration" to 31.12.2026, 11:59 PM; fee payment is not restated.', 'ASRB website / online application portal', 'Verify before paying; do not assume the original 17.12.2026 fee deadline still applies or that it moved.', '20-12-2026', 'High (if applying)'),
 ('MIS-07', 'Correction-window dates after the extension', 'T-3 & T-4', 'Application process', 'NOT ANNOUNCED (unresolved)', 'Original window 18.12.2026-20.12.2026 (with correction fee) is not restated in the 17.12.2026 notice.', 'ASRB website', 'Check for a fresh correction-window notice.', '20-12-2026', 'Medium (if applying)'),
 ('MIS-08', 'Corrigendum to the 11.11.2026 notification', 'T-3 & T-4', 'Corrigendum', 'None issued as on 20-12-2026', 'No corrigendum found on the ASRB notice board.', 'ASRB website', 'Check at each visit; if issued, save to 01_OFFICIAL_NOTIFICATIONS/Corrigendum and update the register.', '20-12-2026', 'Medium'),
 ('MIS-09', 'Separate T-3 and T-4 notifications/syllabi', 'T-3 & T-4', 'Notification / syllabus', 'Not applicable - combined', 'No separate documents were issued; one combined notification and one common syllabus OM (28.09.2026) cover both posts. The T3/T4 syllabus folders contain copies of the same official file.', 'ASRB/ICAR', 'No action; check only if a later notice splits the examinations.', '20-12-2026', 'Low'),
 ('MIS-10', '2026 Preliminary question paper(s) and answer key', 'T-3 & T-4', 'Question paper / answer key', 'NOT YET EXISTING', 'The examination has not been held (Prelims tentatively February 2027).', 'Question paper: candidate login/ASRB; tentative key: asrb.gov.in', 'After the exam, save the official paper and key, check official keys against these registers, and re-run PYQ analysis on the 2026 paper.', '20-12-2026', 'Expected later'),
 ('MIS-11', '2026 Mains question paper(s) and answer key; final answer keys; results; cut-offs', 'T-3 & T-4', 'Question paper / answer key / result', 'NOT YET EXISTING', 'Mains date not announced; results and cut-offs cannot precede the examinations.', 'asrb.gov.in', 'Track after each stage; record objections (Rs. 50 per question, online only) if needed.', '20-12-2026', 'Expected later'),
 ('MIS-12', 'Official 2026 sample questions / mock tests / previous-year papers', 'T-3 & T-4', 'Practice material', 'NOT PUBLISHED', 'ASRB has not published any official sample paper for the 2026 combined examination; there is no 2026 PYQ. All practice in 09 is AI-original.', 'ASRB website (if ever published)', 'If ASRB publishes official samples, save them and label them official; keep AI practice separate.', '20-12-2026', 'Medium'),
 ('MIS-13', 'Any authentic T-4 previous-year question paper (any year)', 'T-4', 'PYQ', 'NOT FOUND', 'No verifiable official T-4 (Senior Technical Assistant, KVKs) question paper or answer key was located. The 2016 combined paper found is for Technical Assistant (T-3) only.', 'ASRB/ICAR official domains; RTI if needed', 'Do not use unverified "T-4 PYQ" material; continue with syllabus-based practice.', '20-12-2026', 'Medium'),
 ('MIS-14', 'T-3 historical PYQs other than 2016', 'T-3', 'PYQ', 'NOT FOUND', 'Only the 2016 CCIITA paper and its Part-I key were collected. No other verifiable ASRB T-3 question papers (e.g. other years or other ICAR institute examinations) were found on official domains.', 'ASRB/ICAR institute websites', 'If a verifiable official paper is found, add it here and re-run the PYQ analysis.', '20-12-2026', 'Medium'),
 ('MIS-15', 'Official 2016 answer key for Part II (Q86-100; Code 01 Agriculture, Code 02 Library Science, Code 03 Engineering/Workshop, Code 04 Hindi)', 'T-3 (historical)', 'Answer key', 'NOT FOUND in collected extract', 'The 2-page Part-I key scan (Q1-85, dated 02.08.2016) does not include the Part-II keys. Q86-100 keys are not available from the collected official material.', 'Not known; possibly in a separate ASRB key for 2016', 'Treat Part-II answers as unverified; do not use them for scoring.', '20-12-2026', 'Low'),
 ('MIS-16', 'Official-domain copy of the 2016 question booklet and answer key', 'T-3 (historical)', 'PYQ / answer key', 'Unofficial host only', 'The 2016 booklet and key scans were obtained from helpBIOTECH (Google Drive), not from asrb.gov.in; asrb.org.in was unreachable and asrb.gov.in did not host them in the searched pages.', 'ASRB website / ICAR institute sites', 'Classified A-/B-equivalent and marked Unverified; seek an official-domain copy if available.', '20-12-2026', 'Low'),
 ('MIS-17', 'Official-domain copy of the 02.06.2016 ASRB notice', 'T-3 (historical)', 'Historical notice', 'ICAR-CRIDA copy only', 'The scanned notice is hosted by ICAR-CRIDA (icar-crida.res.in) with an expired TLS certificate; downloaded with curl -k. Not found on asrb.gov.in.', 'ASRB website', 'Acceptable as a historical reference; classification recorded.', '20-12-2026', 'Low'),
 ('MIS-18', 'Automated recurring monitoring of ASRB updates', 'T-3 & T-4', 'Monitoring', 'NOT CREATED', 'The Chrome browse extension was installed at the user\'s request but the browser remained paired-offline, and no monitoring automation exists. No update notifications are being sent.', 'OpenCode automation tool (if the user asks)', 'Manual check of asrb.gov.in (notice board) is required; ask for a scheduled check to be created explicitly.', '20-12-2026', 'Medium'),
 ('MIS-19', 'Official 2026 vacancy details for any post created after the notification', 'T-3 & T-4', 'Vacancy', 'Not applicable', 'Vacancies are as per Annexure-VII of the 11.11.2026 notification (T-3 1,254; T-4 139). No post-notification change was found.', 'ASRB website', 'Check for corrigenda that revise vacancies.', '20-12-2026', 'Low'),
 ('MIS-20', 'Addendum Notice dated 23.12.2026 - amendment of educational qualification and extension of online application last date', 'T-3 & T-4', 'Notice / Addendum', 'Downloaded - body NOT YET READ (scanned, no text layer)', 'A new notice appeared on the ASRB home page on 23.12.2026 (link title in Hindi: amendment of educational qualification and extension of the last date of online application for the T-3/T-4 Centralized Combined Examination-2026). It may change eligibility and the application last date. The PDF is a single scanned page; its text has not been extracted. A high-res PNG is saved in 12_SOURCE_REGISTER/Evidence/.', 'asrb.gov.in notice board (link above)', 'Read the PNG/PDF manually, extract the new eligibility rules and any new application last date, update Verified_Sources/Download_Register/Missing_Documents, the guides and the schedule status. Do not assume the 31.12.2026 date still applies until verified.', '23-12-2026', 'High'),
]
sheet(wb, 'Missing Documents', 'MISSING / UNAVAILABLE DOCUMENTS AND INFORMATION (as on 20 December 2026)',
      'Everything that could not be obtained or is not yet published is listed here instead of being guessed or fabricated. Update the "Status" and "Date last checked" columns at each review.',
      ['ID', 'Item', 'Post', 'Category', 'Status label', 'What is missing / why', 'Where it should be published (official)', 'Action to track', 'Date last checked', 'Priority'],
      [8, 46, 12, 20, 22, 60, 36, 52, 12, 12], miss, center_cols=(3, 9, 10), row_height=48)
sheet(wb, 'What IS available', 'KEY INFORMATION THAT IS CONFIRMED (not missing)',
      'For quick contrast with the missing items above. Sources: SRC-01 to SRC-06, SRC-07/SRC-08.',
      ['Item', 'Confirmed position', 'Status', 'Source'], [40, 70, 24, 24], [
 ('Notification', 'F. No. 2(2)/2025-Exam dated 11.11.2026; combined for T-3 (ICAR Institutes) and T-4 (KVKs of ICAR)', 'OFFICIALLY CONFIRMED', 'SRC-01/SRC-02'),
 ('Application window', '18.11.2026 to 31.12.2026, 11:59 PM (last date extended by notice dated 17.12.2026)', 'OFFICIALLY CONFIRMED', 'SRC-03'),
 ('Application fee', 'UR: Rs. 300 (T-3 only) / Rs. 300 (T-4 only) / Rs. 600 (both); EWS/OBC: Rs. 150 / Rs. 150 / Rs. 300; SC/ST/PwBD/Women/Transgender/Ex-Servicemen: NIL. Transaction charges borne by the candidate; fee non-refundable.', 'OFFICIALLY CONFIRMED (notification, Annexure-V)', 'SRC-01'),
 ('Age limit', '21 to 30 years as on the closing date of online application; relaxation: SC/ST up to 5 years, OBC (NCL) up to 3 years, PwBD up to 10 years (cumulative where applicable), Ex-Servicemen 3 years after deduction of military service, etc. See Annexure-V.', 'OFFICIALLY CONFIRMED (notification, Annexure-V)', 'SRC-01'),
 ('Educational qualification', 'Relevant Bachelor\'s degree for the chosen functional group, as listed in Annexure-VIII (e.g. B.Sc. Agriculture/Horticulture for Group A; B.V.Sc. & A.H. for Animal Science; B.F.Sc. for Fisheries Science - plus the 18.12.2026 provisional fisheries degrees; Bachelor\'s in Library Science for Group I; BCA/B.Sc. Computer Science/IT or B.Tech/BE IT/CS/ECE for Group J). The qualification table is common to T-3 and T-4.', 'OFFICIALLY CONFIRMED (notification, Annexure-VIII; SRC-04 for fisheries)', 'SRC-01, SRC-04'),
 ('Posts and vacancies', 'T-3: 1,254 (Groups A-J); T-4: 139 (Groups A, B, C, D, J). See 04 for the full group-wise table.', 'OFFICIALLY CONFIRMED', 'SRC-01 Annexure-VII'),
 ('Prelims date', 'February 2027 (exact date to be announced)', 'TENTATIVE', 'SRC-01 footnote **'),
 ('Syllabus', 'OM dated 28.09.2026; common to T-3 and T-4; English PDF 35 pages + Hindi PDF 47 pages', 'OFFICIALLY CONFIRMED', 'SRC-05/SRC-06'),
 ('Scheme', 'Prelims: 100 Q, 60 min, +1/-0.25, qualifying (UR 30%, EWS/OBC 25%, SC/ST/PwBD 20%). Mains: 100 Q x 3 marks = 300, 120 min, -1 per wrong, merit based on Mains only.', 'OFFICIALLY CONFIRMED', 'SRC-01/SRC-05'),
 ('Fisheries eligibility', 'B.Sc. Aquaculture, B.Sc. Zoology, B.Sc. Industrial Fisheries and B.Sc. Zoology (Model 2 Aquaculture) provisionally permitted (Kerala HC order dated 16.12.2026)', 'OFFICIALLY CONFIRMED (provisional, subject to court outcome)', 'SRC-04'),
 ('Addendum notice 23.12.2026', 'NEW notice on the ASRB home page (23.12.2026): amendment of educational qualification and extension of the online application last date for the T-3/T-4 Centralized Combined Examination-2026. Body is a scanned image and has not yet been read. Downloaded and saved (SRC-14); verification pending.', 'DOWNLOADED - UNVERIFIED (scanned, body unread)', 'SRC-14'),
 ('Historical 2016 paper', 'ASRB T-3 common written examination 17.07.2016, 10:00-12:00, single paper; official key Part-I dated 02.08.2016', 'HISTORICAL REFERENCE', 'SRC-09/SRC-10/SRC-11'),
])
wb.save(os.path.join(T12, 'Missing_Documents.xlsx'))
print('Missing_Documents.xlsx saved; items', len(miss))

# ============================================================ Update_History.xlsx
wb = new_wb()
hist = [
 ('2026-12-20', 'v0.1', 'Research start', 'Read the original task prompt; planned the 13-folder structure; installed Python venv with reporting/Excel/PDF libraries.', 'Original prompt; local environment', 'Done'),
 ('2026-12-20', 'v0.2', 'Official sources downloaded', 'Downloaded the 11.11.2026 notification (two copies), the 17.12.2026 application-extension notice, the 18.12.2026 Fisheries eligibility notice, the English and Hindi syllabus PDFs (28.09.2026) and snapshotted the ASRB and ICAR TSD pages. Confirmed no exam date, admit card, city intimation, answer key, result or corrigendum on the ASRB notice board.', 'SRC-01 to SRC-08', 'Done'),
 ('2026-12-20', 'v0.3', 'Historical 2016 research', 'Downloaded the ASRB 02.06.2016 notice (ICAR-CRIDA copy), the 20-page helpBIOTECH scan and the AgriDots PDF. Split the scan into the 18-page bilingual CCIITA-2016 booklet and the 2-page signed Part-I key. Compared the two candidate 2016 papers and found they are different question sets; classified the scan as A-/B-equivalent (unofficial host) and AgriDots as D (third party).', 'SRC-09 to SRC-13', 'Done'),
 ('2026-12-20', 'v0.4', 'Repository tree and official documents placed', 'Created the 13 folders; copied official notifications, syllabus and historical files to their final folders; wrote README notes for notification, PYQ and answer-key subfolders.', 'SRC-01 to SRC-12', 'Done'),
 ('2026-12-20', 'v0.5', 'Official syllabus and pattern documents generated', 'Generated searchable/structured syllabus files, T-3/T-4 complete syllabus compilations, common preliminary and functional-group syllabus PDFs; pattern, marking, schedule-status, eligibility/vacancy and comparison documents; exam-day document.', 'SRC-01, SRC-03 to SRC-06', 'Done'),
 ('2026-12-20', 'v0.6', 'Study material generated', 'Wrote original AI-assisted notes for General Knowledge, General English, Quantitative Aptitude, General Agriculture; technical compendiums and per-group notes for T-3 (A-J) and T-4 (A, B, C, D, J); formula sheet, 150 one-liners, error-log template, last-7-days strategy. All labelled original/AI-assisted, not official.', 'Official syllabus OM 28.09.2026 + general knowledge', 'Done'),
 ('2026-12-20', 'v0.7', 'PYQ analysis of the 2016 official-scan paper', 'Mapped Q1-100 of the official booklet scan by section/area/topic with the official Part-I key (Q1-85; Q10 = B+D); produced subject-wise and topic-wise distributions, repeated-concept notes, Top-100 priority topics (91 observed + 9 syllabus-expected with no 2016 evidence) and difficulty/pattern observations. AgriDots excluded from counts.', 'SRC-10, SRC-11; SRC-12 excluded from counts', 'Done'),
 ('2026-12-20', 'v0.8', 'Practice questions and mock tests generated', 'Created 200 original Prelims MCQs (50 each GK, English, Quant, Agriculture) with answers and explanations, two 100-question full-length Prelims mocks, 105 T-3 Mains sectional questions across groups A-J, 55 T-4 Mains sectional questions across A, B, C, D, J. All labelled original AI practice, not PYQs.', 'Official syllabus and pattern', 'Done'),
 ('2026-12-20', 'v0.9', '30-day study plan generated', 'Master plan, printable daily timetable, daily checklist, T-3 and T-4 technical tracks, revision/error-analysis plan and exam-day strategy. 90%+ stated as a target, not a guarantee; Mains track adaptable to group choice.', 'Official syllabus and pattern', 'Done'),
 ('2026-12-20', 'v1.0', 'Excel trackers generated', 'Built the 10-sheet main performance tracker, Study_Tracker, Mock_Test_Tracker, Syllabus_Completion and PYQ_Tracker with live formulas and blank input rows.', 'Official pattern/marking', 'Done'),
 ('2026-12-20', 'v1.1', 'Source registers generated', 'Built Verified_Sources, Download_Register (attempts, downloaded files with SHA-256, full file inventory), Missing_Documents and this Update_History; saved evidence snapshots.', 'All sources', 'Done'),
 ('2026-12-20', 'v1.2', 'Final reports generated', 'Wrote the Complete Exam Guide, T-3 Exam Guide, T-4 Exam Guide, Exam Comparison, Preparation Roadmap and Research Gaps report; wrote the repository README with inventory.', 'All sources', 'Done'),
 ('2026-12-20', 'v1.3', 'Validation and packaging', 'Validated every PDF (PyMuPDF open + page count), zero-byte and HTML-masquerade checks, register-to-file existence checks, workbook sheet-name checks; created ICAR_ASRB_2026_COMPLETE_PREPARATION.zip.', 'Validation script output; see 13_FINAL_REPORT/Validation_Report.txt', 'Done'),
]
ws = sheet(wb, 'Update History', 'UPDATE HISTORY - how this repository was researched and built (all work on 20 December 2026)',
      'This repository was built in a single research session on 20 December 2026. No later official updates existed at that time. When ASRB publishes new information, add a new row with the date, version, what changed, the official source and the files updated.',
      ['Date', 'Version', 'Action', 'Details', 'Source / evidence', 'Status'], [12, 8, 30, 96, 40, 8], hist, center_cols=(1, 2, 6), row_height=52)
sheet(wb, 'Monitoring Status', 'MONITORING STATUS - READ THIS BEFORE ASSUMING UPDATES ARE TRACKED',
      'Honest statement of what is and is not automatic.', ['Item', 'Status', 'Details'], [36, 30, 90], [
 ('Recurring monitoring automation', 'NOT CREATED', 'No scheduled job, cron, watcher or notification exists. Nothing will alert you automatically when ASRB publishes a date or admit-card notice. The repository is an offline snapshot as on 20 December 2026.'),
 ('Chrome browse extension', 'Installed; paired-offline', 'The user-requested install command (irm https://opencode.ai/browse/install.ps1 | iex) was run, but the paired browser did not connect. Research was therefore done with direct HTTP requests and PyMuPDF.'),
 ('Manual check - where', 'ASRB website', 'https://asrb.gov.in/ - home-page notice board, plus the Candidate Corner / Exam section. Also check the online application portal for fee-payment and correction-window notices.'),
 ('Manual check - when', 'From mid-January 2027', 'Weekly until the Prelims date is announced; daily once the admit-card window approaches; after the exam for answer keys, objections and results.'),
 ('What to do when something is published', 'Update in this order', '1) Save the official PDF to 01_OFFICIAL_NOTIFICATIONS (or the relevant folder) without overwriting earlier versions. 2) Add a row to Verified_Sources.xlsx and Download_Register.xlsx with SHA-256. 3) Update Missing_Documents.xlsx. 4) Add an Update_History row. 5) Update 02_EXAM_DATES_AND_TIMINGS and regenerate if needed.'),
 ('If you want automatic updates', 'Ask explicitly', 'Ask for a recurring check to be created (for example a daily or weekly check of https://asrb.gov.in/). It will only be claimed as active once it actually exists.'),
])
wb.save(os.path.join(T12, 'Update_History.xlsx'))
print('Update_History.xlsx saved')

io.open(os.path.join(T12, 'README.md'), 'w', encoding='utf-8', newline='\n').write('''# Source Register (12)

| File | Content |
|---|---|
| `Verified_Sources.xlsx` | 13 researched sources (SRC-01 to SRC-13): exact title, examination, type, publisher, official URL, publication date, download date, verification, local path, status, reliability classification, notes; plus status-label definitions, wording ambiguities and verification method. |
| `Download_Register.xlsx` | Every download attempt (including rejected/irrelevant ones), every downloaded file with SHA-256 and page count, and a complete inventory of generated deliverables. |
| `Missing_Documents.xlsx` | 19 unavailable or not-yet-published items with status labels, why they are missing, where they will be published and how to track them; plus a sheet of confirmed information. |
| `Update_History.xlsx` | Version history of this build, and an honest Monitoring Status sheet (no automation exists). |
| `Evidence/` | Raw ASRB home-page snapshot, parsed links list and ICAR TSD page captured on 20 December 2026, plus a README. |

**Key verification facts (20 December 2026):** official files came from `asrb.gov.in` (notifications, notices, syllabus) and `icar.org.in` (TSD page). The historical 2016 question booklet and key scans came from an unofficial host (helpBIOTECH, Google Drive) and are marked Unverified; the ICAR-CRIDA copy of the 2016 notice required `curl -k` because the host's TLS certificate had expired. The AgriDots 2016 PDF is a third-party reconstruction (classification D), not an official PYQ. No 2026 question paper, answer key, result, exam date, admit card or city intimation exists yet.
''')
print('registers done')
