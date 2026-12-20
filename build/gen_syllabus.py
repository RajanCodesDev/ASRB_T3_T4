# -*- coding: utf-8 -*-
import os, sys, json, shutil, re
sys.path.insert(0, os.path.dirname(__file__))
from docgen import build_pdf, md_to_blocks
from data_official import *

SYL = json.load(open(os.path.join(ROOT, '_research', 'syllabus_clean.json'), encoding='utf-8'))
GROUPS = {g['code']: g for g in SYL['groups']}
PAGE_REF = {'A': 'pp. 6-8', 'B': 'pp. 9-13', 'C': 'pp. 14-17', 'D': 'pp. 18-19', 'E': 'pp. 19-22', 'F': 'p. 23', 'G': 'pp. 24-26', 'H': 'pp. 27-30', 'I': 'pp. 31-32', 'J': 'pp. 33-35'}
T4_APPLICABLE = ['A', 'B', 'C', 'D', 'J']

def seq_nums(units):
    return [u['num'] for u in units] == list(range(1, len(units) + 1))

def group_blocks(code, for_post=None):
    g = GROUPS[code]
    b = [('h1', 'Functional Group (%s): %s' % (code, g['name']))]
    if for_post == 'T3':
        app = 'Applicable to T-3 (vacancies: %d - %s).' % (g['t3'], g['t3_breakup'])
    elif for_post == 'T4':
        app = 'Applicable to T-4 (vacancies: %d - %s).' % (g['t4'], g['t4_breakup'])
    else:
        app = 'T-3 vacancies: %d (%s). T-4 vacancies: %d (%s).' % (g['t3'], g['t3_breakup'], g['t4'], g['t4_breakup'])
    b.append(('small', 'Official syllabus reference: Annexure-II, Mains Examination (Paper-II), %s of the English syllabus PDF dated 28.09.2026. %s' % (PAGE_REF[code], app)))
    seq = seq_nums(g['units'])
    for bi, blk in enumerate(g['pre']):
        if bi == 0 and not g['units']:
            b.append(('h2', 'Topic Block %d' % (bi + 1)))
        b.append(('p', blk['text']))
    for i, u in enumerate(g['units']):
        txt = u['text']
        mm = re.match(r'^([^.:]{2,90})[.:]\s*(.*)$', txt)
        if mm and len(mm.group(1).split()) <= 12:
            head, rest = mm.group(1).strip(), mm.group(2).strip()
        else:
            head, rest = None, txt
        label = ('%d. ' % u['num']) if seq else 'Topic Block %d: ' % (len(g['pre']) + i + 1)
        if head:
            b.append(('h2', label + head))
            if rest: b.append(('p', rest))
        else:
            b.append(('h2', label.rstrip(': ') if not seq else '%d.' % u['num']))
            b.append(('p', rest))
        for x in u['body']:
            if x['type'] == 'bullet':
                b.append(('p', '  -  ' + x['text']))
            elif x['type'] == 'sub':
                b.append(('p', '**%s** %s' % (x['num'], x['text'])))
            else:
                b.append(('p', x['text']))
    return b

PRELIM_BLOCKS = [
 ('h1', 'Preliminary Examination (Paper-I) - Syllabus'),
 ('small', 'Official source: Annexure-II, "Syllabus for Preliminary Examination (Paper-I)", pages 4-5 of the official English syllabus PDF dated 28.09.2026 (ICAR OM F. No. TS-19(6)/2024-Estt.IV (E-332924)). Common for T-3 and T-4.'),
 ('h2', '1. General Knowledge (25 questions, 25 marks)'),
 ('p', 'Questions in this component will be aimed at testing the candidates\' general awareness of the environment around them and its application to society. Questions will also be designed to test knowledge of current events and of such matters of everyday observation and experience in their scientific aspect as may be expected of any person of graduate level. The test will also include questions relating to India and its neighbouring countries especially pertaining to History, Culture, Geography, Economic Science, general Policy and Scientific Research.'),
 ('h2', '2. General English (25 questions, 25 marks)'),
 ('p', 'Candidates\' ability to understand correct English, their basic comprehension and writing ability, etc. would be tested. (As per the scheme, questions are set in English and Hindi except for the General English section.)'),
 ('h2', '3. Quantitative Aptitude (25 questions, 25 marks)'),
 ('p', 'The questions will be designed to test the ability of appropriate use of numbers and number sense of the candidate. The scope of the test will be computation of whole numbers, decimals, fractions and relationships between numbers; Percentage; Ratio & Proportion; Square Roots; Averages; Interest; Profit and Loss; Discount; Partnership Business; Mixture and Alligation; Time and Distance; Time & Work; basic algebraic identities of School Algebra & Elementary surds; Graphs of Linear Equations; Triangle and its various kinds of centres; Congruence and similarity of triangles; Circle and its chords, tangents, angles subtended by chords of a circle, common tangents to two or more circles; triangle; Quadrilateral; regular Polygons; Circle; Right Prism; Right Circular Cone; Right Circular Cylinder; Sphere; hemispheres; rectangular Parallelepiped; Regular Right Pyramid with triangular or square base; Trigonometric ratio; Degree and Radian Measures; Standard Identities; Complementary angles; Heights and Distances; Histogram; Frequency polygon; Bar diagram & Pie Chart, etc.'),
 ('h2', '4. General Agriculture (25 questions, 25 marks)'),
 ('numbers', [
  '**Agro-ecosystems:** Agronomic principles and practices and Agro-Meteorology; Dryland Farming and Agroforestry; Soils Testing and Fertility Management; Integrated Farming Systems; Climate Change and its impact on Indian agriculture.',
  '**Crop diversity and protection:** Diversity of Cereal Crops, Pulses, Oilseeds, Forage crops, Horticultural Crops; Principles of Plant Breeding; Seed Production; Tissue Culture and Plant Propagation Techniques; Major diseases and their management of selected crop plants: Rice, Wheat, Maize, Sugarcane, Potato, Citrus and Papaya; Weeds and their management.',
  '**Animal sciences:** Concept of Animal Breeding; Animal Cloning; Basics of Animal Health; Animal Production: Livestock, Poultry, Duckery; Small ruminants; Bee keeping; Fisheries - Fresh water and Marine fish resources.',
  '**Engineering, technology and economics:** Farm Machinery; Agri-energy; Ergonomics and Women-friendly equipment; Post-Harvest Technology; Information and Communication Technologies in agriculture; Agri-business; Socio-economic aspects of agriculture and allied sectors; Types and systems of farming and factors affecting them; Agricultural price policy; Crop Insurance.',
  '**Institutions and extension:** Role of ICAR, NAARM and Agricultural Universities in Indian Agriculture; Indigenous Knowledge Systems in Agriculture; Role of Krishi Vigyan Kendras (KVKs) in dissemination of Agricultural technologies; Non-Government Organization (NGO) and self-help group approach for rural development; Human Resource Development in Agricultural Research; Role of co-operatives in agricultural economy; New Education Policy 2020.',
  '**Regulation in agriculture:** Seed Act, 1966; Protection of Plant Varieties and Farmers\' Rights Act, 2001; Biodiversity Act, 2002 & its amendment 2023; Insecticide Act, 1968; Plant Quarantine (Order) 2003; National Biodiversity Authority; DPV & FR Authority; DPPQ&S.',
  '**International organizations globally:** CIMMYT, IRRI, ICRISAT, IITA, CIAT, IWMI, ICARDA.',
 ]),
 ('note', 'Transcription note: the official English syllabus PDF is an OCR-scanned document. This Preliminary syllabus text was manually cleaned from pages 4-5 of that PDF. In case of any doubt the official PDF (saved in this repository) prevails.'),
]

def scheme_blocks():
    return [
     ('h1', 'Official Scheme of Examination (Annexure-I of the Syllabus OM and Annexure-IV/VI of the Notification)'),
     ('p', 'The ICAR Office Memorandum F. No. TS-19(6)/2024-Estt.IV (E-332924) dated 28.09.2026 notified the Scheme & Syllabus for the posts of Technical Assistant (T-3) in ICAR Institutes and Senior Technical Assistant (T-4) in KVKs of ICAR under direct recruitment. The same syllabus document applies to both posts. The ASRB notification dated 11.11.2026 (F. No. 2(2)/2025-Exam) adopts it for the Centralized Combined Examination-2026.'),
     ('h2', 'A. Paper-I Preliminary Examination (Qualifying Paper)'),
     ('table', [['Section', 'Subject', 'Questions', 'Marks', 'Duration', 'Per-question marks'],
                ['1', 'General Knowledge', '25', '25', '1 hour (combined)', '1'],
                ['2', 'General English', '25', '25', '', '1'],
                ['3', 'Quantitative Aptitude', '25', '25', '', '1'],
                ['4', 'General Agriculture', '25', '25', '', '1'],
                ['Total', 'Paper-I Preliminary', '100', '100', '1 hour', 'Negative 0.25 per wrong answer']], None, 8.2),
     ('bullets', ['Objective type multiple choice questions; questions in English and Hindi except the General English section.',
                  'Negative marking of 0.25 marks per wrong answer; no rounding off of fractions of marks.',
                  'Qualifying (not merit-determining for final selection) but decisive for shortlisting to Mains: shortlisting is in the ratio of 1:15 of the vacancies of each functional group, category-wise, on the basis of Preliminary performance.',
                  'Minimum qualifying marks: UR 30%, EWS/OBC 25%, SC/ST/PwBD 20%. The actual cut-off for shortlisting may be higher.']),
     ('h2', 'B. Paper-II Mains Examination (Merit-determining)'),
     ('bullets', ['Objective type multiple choice questions based on the domain/subject-specific knowledge of the candidate in the chosen Functional Group/Sub-group.',
                  'Duration: 2 hours. 100 questions, 300 marks, each question carrying 3 marks.',
                  'Negative marking: the syllabus OM states 1 mark (i.e. 0.33 per wrong answer); the notification\'s plan of Mains states "1/3 marks (i.e. 1 marks)" per wrong answer. Under either reading the deduction is 1 mark per wrong answer (one-third of the 3 marks); there is no rounding off of fractions. (See the ambiguity note in the Exam Pattern document.)',
                  'No interview. Selection is based on performance in the Mains Examination only.',
                  'Minimum qualifying marks in Mains: UR 30%, EWS/OBC 25%, SC/ST/PwBD 20%. Candidates below the minimum qualifying marks are not considered; actual cut-off may be higher.']),
     ('h2', 'C. Other provisions'),
     ('bullets', ['A candidate may apply for T-3 only, T-4 only, or both posts, based on eligibility. If both, the order of preference must be given in the application and is final.',
                  'A candidate is allowed to apply for only ONE Functional Group/Sub-group, irrespective of eligibility for more than one.',
                  'Normalization of marks applies wherever the CBT is conducted in multiple sessions for the same syllabus; normalized marks are used for shortlisting, final merit and cut-off.',
                  'Tie-break (in order): (a) more marks in Preliminary CBT; (b) more marks in Section 3 Quantitative Aptitude of Preliminary CBT; (c) older candidate in age.']),
     ('h2', 'Functional groups/sub-groups notified in the syllabus'),
     ('table', [['Code', 'Functional Group / Sub-group']] + [[c, GROUPS[c]['name']] for c in 'ABCDEFGHIJ'], None, 8.4),
     ('p', 'T-4 has vacancies in only five of these groups (A, B, C, D, J) under this notification. T-3 has vacancies in all ten groups. The syllabus content is common where a group is applicable to both posts.'),
    ]

def doc(title, subtitle, blocks, path):
    out = build_pdf(os.path.join(REPO, path), title, blocks, subtitle=subtitle)
    print('PDF', path)

common_note = ('note', 'Transcription and applicability: The official syllabus dated 28.09.2026 is a COMMON document for T-3 and T-4 and the same Paper-I and Paper-II syllabus is notified for both. No separate T-4-only or T-3-only syllabus has been notified. The distinction between the posts lies in (a) the functional groups for which vacancies exist (T-3: all 10 groups; T-4: only Agriculture, Animal Science, Fisheries Science, Social Science-Home Science/Community Science and Information Technology), and (b) the post/ pay level/ vacancy and preference choice. This PDF is a cleaned searchable transcription of the official English PDF; the official PDF is saved in 03_OFFICIAL_SYLLABUS and remains authoritative.')

# 1. Common Preliminary
doc('Common Preliminary Syllabus - Paper-I (T-3 & T-4)',
    'Centralized Combined Examination 2026 | ICAR-ASRB | Official syllabus dated 28.09.2026 | Research status as on 20 December 2026',
    PRELIM_BLOCKS, '03_OFFICIAL_SYLLABUS/Common_Preliminary/Common_Preliminary_Syllabus.pdf')

# 2. Functional Group Syllabus (all 10)
b = [('h1', 'Overview of Functional Groups (Mains Paper-II)'),
     ('p', 'The Mains paper is functional-group specific. The table below lists all ten groups notified in the syllabus, with the number of T-3 and T-4 vacancies notified on 11.11.2026 (tentative) and the pages of the official English syllabus PDF on which each group\'s syllabus appears.'),
     ('table', [['Code', 'Functional Group / Sub-group', 'T-3 vacancies', 'T-4 vacancies', 'Official PDF pages']] +
               [[c, GROUPS[c]['name'], str(GROUPS[c]['t3']), str(GROUPS[c]['t4']), PAGE_REF[c]] for c in 'ABCDEFGHIJ'] +
               [['', 'Total', str(VAC_T3_TOTAL), str(VAC_T4_TOTAL), '']], None, 8.0),
     ('note', 'Vacancy figures are tentative as per Annexure-VII of the notification dated 11.11.2026. A T-4 vacancy exists only in groups A, B, C, D and J. For groups E, F, G, H and I there is no T-4 vacancy in this recruitment, although the syllabus document (being common) prints their syllabus. Group C (Fisheries) for T-4 is Laboratory Technician (Fisheries) only (7 posts).'),
     ('pagebreak',)]
for c in 'ABCDEFGHIJ':
    b += group_blocks(c)
    b.append(('pagebreak',))
doc('Functional Group Syllabus - Mains Paper-II (All 10 Functional Groups, A-J)',
    'Official ICAR/ASRB syllabus dated 28.09.2026, cleaned searchable transcription | Common to T-3 and T-4 | Research status as on 20 December 2026',
    b, '03_OFFICIAL_SYLLABUS/Functional_Groups/Functional_Group_Syllabus.pdf')

# 3. T3 complete
b = [('callout', 'This document contains the complete syllabus applicable to Technical Assistant (T-3) in ICAR Institutes: the common Preliminary syllabus (Paper-I) and the Mains syllabus (Paper-II) for ALL TEN functional groups (A-J). T-3 has notified vacancies in all ten groups. The Mains paper of the group chosen in the application is the one the candidate attempts.'),
     ('small', 'Official sources: ICAR OM F. No. TS-19(6)/2024-Estt.IV (E-332924) dated 28.09.2026 (English PDF: https://asrb.gov.in/asset/pdf/netSyllabus/T3T4%20Syllabus.pdf; Hindi PDF: https://asrb.gov.in/asset/pdf/netSyllabus/Syllabus%20Hindi%20T3T4.pdf) and ASRB Notification F. No. 2(2)/2025-Exam dated 11.11.2026.'),
     ('pagebreak',)]
b += scheme_blocks()
b += [('pagebreak',)] + PRELIM_BLOCKS + [('pagebreak',), ('h1', 'Mains Examination (Paper-II) - Functional Group Syllabus (All 10 groups applicable to T-3)')] + [common_note, ('pagebreak',)]
for c in 'ABCDEFGHIJ':
    b += group_blocks(c, 'T3'); b.append(('pagebreak',))
doc('T3 Complete Syllabus - Technical Assistant (T-3), ICAR Institutes',
    'Preliminary (Paper-I) + Mains (Paper-II) for all ten Functional Groups A-J | Official syllabus dated 28.09.2026, cleaned searchable transcription | Common with T-4 where groups overlap',
    b, '03_OFFICIAL_SYLLABUS/T3/T3_Complete_Syllabus.pdf')

# 4. T4 complete
b = [('callout', 'This document contains the complete syllabus applicable to Senior Technical Assistant (T-4) in KVKs of ICAR. The official syllabus dated 28.09.2026 is COMMON with T-3: T-4 candidates attempt the same common Preliminary paper (Paper-I) and, for the functional group chosen, the same Paper-II syllabus as T-3 candidates. For T-4 only FIVE functional groups have vacancies: (A) Agriculture, (B) Animal Science, (C) Fisheries Science, (D) Social Science-Home Science/Community Science and (J) Information Technology. Groups E, F, G, H and I have NO T-4 vacancies in this notification.'),
     ('note', 'Do not create or assume a different T-4 syllabus: none has been notified. The five applicable group syllabi are reproduced below; the remaining five groups are listed in the overview table and are printed in the official common syllabus but do not apply to T-4 recruitment under the 11.11.2026 notification.'),
     ('pagebreak',)]
b += scheme_blocks()
b += [('h2', 'Functional group applicability for T-4'),
      ('table', [['Code', 'Functional Group / Sub-group', 'T-4 vacancies', 'T-4 syllabus applicability']] +
                [[c, GROUPS[c]['name'], str(GROUPS[c]['t4']), ('APPLICABLE - reproduced in this document' if c in T4_APPLICABLE else 'NO T-4 VACANCY in this notification')] for c in 'ABCDEFGHIJ'] +
                [['', 'Total T-4', str(VAC_T4_TOTAL), 'Five applicable groups']], None, 7.9),
      ('pagebreak',)] + PRELIM_BLOCKS + [('pagebreak',), ('h1', 'Mains Examination (Paper-II) - Functional Group Syllabus applicable to T-4')] + [common_note, ('pagebreak',)]
for c in T4_APPLICABLE:
    b += group_blocks(c, 'T4'); b.append(('pagebreak',))
doc('T4 Complete Syllabus - Senior Technical Assistant (T-4), KVKs of ICAR',
    'Common Preliminary (Paper-I) + Mains (Paper-II) for the five Functional Groups with T-4 vacancies (A, B, C, D, J) | Official syllabus dated 28.09.2026, cleaned searchable transcription',
    b, '03_OFFICIAL_SYLLABUS/T4/T4_Complete_Syllabus.pdf')

# 5. copy structured files
try:
    shutil.copyfile(os.path.join(ROOT, '_research', 'syllabus_clean.md'), os.path.join(REPO, '03_OFFICIAL_SYLLABUS/English_Syllabus/T3T4_Syllabus_Cleaned_Searchable_2026.md'))
    shutil.copyfile(os.path.join(ROOT, '_research', 'syllabus_clean.json'), os.path.join(REPO, '03_OFFICIAL_SYLLABUS/English_Syllabus/T3T4_Syllabus_Structured_2026.json'))
except Exception as e:
    print('copy error', e)
# cleaned markdown in functional groups folder as well
shutil.copyfile(os.path.join(ROOT, '_research', 'syllabus_clean.md'), os.path.join(REPO, '03_OFFICIAL_SYLLABUS/Functional_Groups/Functional_Group_Syllabus_Cleaned_Searchable.md'))
print('done')
