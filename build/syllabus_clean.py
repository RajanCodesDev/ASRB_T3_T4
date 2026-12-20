# -*- coding: utf-8 -*-
"""Clean the OCR text layer of the official T-3/T-4 syllabus (English) into structured JSON/Markdown.
The official PDF remains the authoritative source; this is a best-effort searchable transcription."""
import pymupdf, re, json, os, sys
sys.stdout.reconfigure(encoding='utf-8')
ROOT = r'C:\Users\shive\Desktop\AsrbT3_T4'
PDF = os.path.join(ROOT, '_research', 'incoming', 'T3T4_Syllabus_English.pdf')
doc = pymupdf.open(PDF)
pages = [p.get_text() for p in doc]

GROUPS = [
 dict(code='A', name='Field/Farm Technician & Laboratory Technician (Agriculture)', short='Agriculture', pages=[6, 7, 8], start_after='(AGRICULTURE)', t3=699, t4=73, t3_breakup='FFT 476 + Lab Tech 223', t4_breakup='FFT 47 + Lab Tech 26'),
 dict(code='B', name='Field/Farm Technician & Laboratory Technician (Animal Science)', short='Animal Science', pages=[9, 10, 11, 12, 13], start_after='(ANIMAL SCIENCE)', t3=115, t4=9, t3_breakup='FFT 50 + Lab Tech 65', t4_breakup='FFT 1 + Lab Tech 8'),
 dict(code='C', name='Field/Farm Technician & Laboratory Technician (Fisheries Science)', short='Fisheries Science', pages=[14, 15, 16, 17], start_after='(FISHERIES SCIENCE)', t3=90, t4=7, t3_breakup='FFT 57 + Lab Tech 33', t4_breakup='Lab Tech (Fisheries) 7 only'),
 dict(code='D', name='Field/Farm Technician & Laboratory Technician (Social Science-Home Science/Community Science)', short='Home Science/Community Science', pages=[18, 19], start_after='(HOME SCIENCE / COMMUNITY SCIENCE)', t3=5, t4=2, t3_breakup='FFT 2 + Lab Tech 3', t4_breakup='FFT 1 + Lab Tech 1'),
 dict(code='E', name='Workshop Staff (Civil Engineering)', short='Civil Engineering', pages=[19, 20, 21, 22], start_after='(CNIL ENGINEERING)', t3=51, t4=0, t3_breakup='Workshop Staff 51', t4_breakup='No T-4 vacancy'),
 dict(code='F', name='Workshop Staff (Agricultural Engineering)', short='Agricultural Engineering', pages=[23], start_after='(AGRICULTURAL ENGINEERING)', t3=42, t4=0, t3_breakup='Workshop Staff 42', t4_breakup='No T-4 vacancy'),
 dict(code='G', name='Workshop Staff (Electrical Engineering)', short='Electrical Engineering', pages=[23, 24, 25, 26], start_after='(ELECTRICAL ENGINEERING)', t3=35, t4=0, t3_breakup='Workshop Staff 35', t4_breakup='No T-4 vacancy'),
 dict(code='H', name='Workshop Staff (Electronics & Instrumentation Engineering)', short='Electronics & Instrumentation Engineering', pages=[27, 28, 29, 30], start_after='(ELECTRONICS AND INSTRUMENTATION ENGINEERING)', t3=25, t4=0, t3_breakup='Workshop Staff 25', t4_breakup='No T-4 vacancy'),
 dict(code='I', name='Library/Information Science/Documentation Staff', short='Library & Information Science', pages=[31, 32], start_after='LIBIU{RYINFOR]yIATION SCIENCE/DOCUMENTATION STAFF', t3=59, t4=0, t3_breakup='Library/Information/Documentation 59', t4_breakup='No T-4 vacancy'),
 dict(code='J', name='Information Technology', short='Information Technology', pages=[33, 34, 35], start_after='(J) INFORMATTON TECHNOLOGY', t3=133, t4=48, t3_breakup='IT 133', t4_breakup='IT 48'),
]

REPL = [
 ("I(NOWLEDGE", "KNOWLEDGE"), ("Oualifvins", "Qualifying"), ("Enelish", "English"), ("Knowledse", "Knowledge"),
 ("Sulect", "Subject"), ("ftinctions", "functions"), ("PAPER.II", "PAPER-II"), ("PAPER-II", "PAPER-II"),
 ("GAPER-II", "PAPER-II"), ("GAPER.II", "PAPER-II"), ("GAPER.II", "PAPER-II"), ("GAPER-II", "PAPER-II"),
 ("WORKSTTOP", "WORKSHOP"), ("woRKsHoP", "WORKSHOP"),
 ("T'ARM", "FARM"), ("tr'ARM", "FARM"), ("TIELDIFARM", "FIELD/FARM"), ("FIELD/T'ARM", "FIELD/FARM"),
 ("FIRHERIES", "FISHERIES"), ("Firheries", "Fisheries"), ("FlSHERIES", "FISHERIES"),
 ("INFORMATTON", "INFORMATION"), ("INFOR]yIATION", "INFORMATION"), ("LIBIU{RY", "LIBRARY"),
 ("CNIL", "CIVIL"), ("Engi neering", "Engineering"), ("EngineeringMathematics", "Engineering Mathematics"),
 ("Argo-Meteorology", "Agro-Meteorology"),
 ("metabol ism", "metabolism"), ("Soi l-water-plant", "Soil-water-plant"), ("Soilerosion", "Soil erosion"),
 ("draught", "drought"), ("respiratioNi", "respiration;"), ("respirationi", "respiration;"),
 ("Gr, C+ and CAM", "C3, C4 and CAM"), ("Cr, C+ and CAM", "C3, C4 and CAM"),
 ("p{eservation and packagi.ng", "preservation and packaging"), ("nutdtion", "nutrition"), ("prodgct", "product"), ("cqreals", "cereals"),
 ("productiorr", "production"), ("food productiorr", "food production"),
 ("lPR", "IPR"), ("(lPR)", "(IPR)"),
 ("Kendra's", "Kendras"),
 ("Micro nutrient", "Micronutrient"),
 ("Respiration.-Mechanism", "Respiration: Mechanism"),
 ("S.P. C.A.", "SPCA"), ("Veterolegal", "Vetero-legal"), ("veterolegal", "vetero-legal"),
 ("Chemo-receptors", "Chemoreceptors"), ("groMh", "growth"),
 ("Data represenation", "Data representation"), ("VO and Memory", "I/O and Memory"), ("De-Morgan's", "De Morgan's"),
 ("multi- vibrator", "multivibrator"), ("Multi- vibrator", "Multivibrator"), ("Op- amp", "Op-amp"),
 ("NaiVe", "Naive"), ("Machine Leaming", "Machine Learning"), ("Industrialautomation", "industrial automation"),
 ("Thing Speak", "ThingSpeak"), ("opc-uA", "OPC-UA"), ("Modbus TCp", "Modbus TCP"), ("CpS", "CPS"),
 ("l.l", "1.1"), ("l.2", "1.2"), ("Scien tometrics", "Scientometrics"), ("Bibl iometics", "Bibliometrics"),
 ("Llbrary", "Library"), ("Lib rary", "Library"),
 ("biologicalproperties", "biological properties"), ("ofplant", "of plant"), ("materia1", "material"),
 ("Agro ecology", "Agro-ecology"), ("Agro-forestry", "Agroforestry"), ("Agroforestry", "Agroforestry"),
 ("Agroforestry", "Agroforestry"), ("Agroforestry", "Agroforestry"), ("high-yielding", "high-yielding"),
 ("cross-over", "cross-over"), ("Plant Physiology", "Plant Physiology"),
 ("Agricultural price policy", "Agricultural price policy"), ("Agri-business", "Agri-business"),
 ("Agroforestry Systems", "Agroforestry Systems"), ("Agro-forestry", "Agroforestry"),
 ("socio-economic", "socio-economic"), ("Non-Government Organisation", "Non-Government Organisation"),
 ("Green house", "Greenhouse"), ("green house", "greenhouse"), ("Soil-physical", "Soil - physical"),
 ("Agroforestry", "Agroforestry"), ("Agri-energy", "Agri-energy"), ("Agri-business", "Agri-business"),
 ("Milk and Milk Products Technology", "Milk and Milk Products Technology"),
 ("Intemet", "Internet"), ("CryptograPhY", "Cryptography"), ("data comPression", "data compression"),
 ("ferrities", "ferrites"), ("ElectricalMaterials", "Electrical Materials"), ("ComputerFundamentals", "Computer Fundamentals"),
 ("PROCESSINSTRUMENTATION", "PROCESS INSTRUMENTATION"), ("SoftwareEngineering", "Software Engineering"),
 ("ARTIF'ICIAL", "ARTIFICIAL"), ("CYBER.PHYSICAL", "CYBER-PHYSICAL"), ("PROCESSINSTRUMENTATION", "PROCESS INSTRUMENTATION"),
 ("l. Engineering Mathematics", "1. Engineering Mathematics"), ("l. Operating System Concepts", "1. Operating System Concepts"),
 ("Knowledge Organization Organization", "Knowledge Organization: Organization"), ("knowledgeilnformation", "knowledge/information"),
 ("Lin guistics", "Linguistics"), ("Lib rary", "Library"), ("qbjectives", "objectives"),
 ("package practices", "package practices"), ("package practices", "package practices"),
 ("\\bl\\. Engineering", "1. Engineering"),
]
GENERIC = [
 (r'\s+([,.;:])', r'\1'),
 (r'\(\s+', '('), (r'\s+\)', ')'),
]

BOILER = {
 'Centralized Recruitment Examination for Technical Assistant (T-3) in respect of',
 'ICAR Institutes and Senior Technical Assistant (T-4) in respect of KVKs of ICAR.',
 'SYLLABUS FOR', 'MAINS EXAMINATION (PAPER.II)', 'MAINS EXAMINATION (PAPER-II)', 'MAINS EXAMINATION GAPER-II)',
 'MAINS EXAMINATION GAPER.II)', 'MAINS EXAMINATION (PAPER.II)', 'FUNCTIONAL GROUP:',
}
def is_noise(l):
    s = l.strip()
    if not s: return True
    if s in BOILER: return True
    if re.match(r'^Page \d+ of\s*35$', s): return True
    if re.match(r'^(M|Y|ffi|w|a|\.|\)|,|\*)$', s): return True
    if re.match(r'^\d{1,2}[\.\)]?$', s): return True   # stray margin numbers
    if s.startswith('######## PAGE'): return True
    if re.match(r'^\(?[A-J]\)\s', s) and len(s) < 80: return True
    if any(k in s for k in ["FIELD/tr'ARM", 'TIELDIFARM', 'WORKSTTOP', 'woRKsHoP', 'INFORMATTON', 'CNIL', 'LIBIU{RY']): return True
    if s in ('(ANIMAL SCIENCE)', '(FISHERIES SCIENCE)', '(HOME SCIENCE / COMMUNITY SCIENCE)', '(AGRICULTURAL ENGINEERING)', '(ELECTRICAL ENGINEERING)', '(ELECTRONICS AND INSTRUMENTATION ENGINEERING)', '(AGRICULTURE)', ')'): return True
    return False

def clean_text(t):
    for a, b in REPL:
        t = t.replace(a, b)
    for a, b in GENERIC:
        t = re.sub(a, b, t)
    return t

def body_text(g):
    if g['code'] == 'D':
        p19 = pages[18]; pgs = [pages[17], p19[:p19.find('SYLLABUS FOR')]]
    elif g['code'] == 'E':
        p19 = pages[18]; pgs = [p19[p19.find('(CNIL ENGINEERING)'):]] + [pages[19], pages[20], pages[21]]
    elif g['code'] == 'F':
        pgs = [pages[22]]
    elif g['code'] == 'G':
        p23 = pages[22]; pgs = [p23[p23.find('(ELECTRICAL ENGINEERING)') - 200:]] + [pages[23], pages[24], pages[25]]
    elif g['code'] == 'H':
        pgs = [pages[26], pages[27], pages[28], pages[29]]
    else:
        pgs = [pages[p - 1] for p in g['pages']]
    body = '\n'.join(pgs)
    idx = body.find(g['start_after'])
    assert idx >= 0, g['code']
    body = body[idx + len(g['start_after']):]
    lines = [clean_text(l.rstrip()) for l in body.split('\n')]
    kept = [l.strip() for l in lines if not is_noise(l)]
    return kept

def paragraphs(kept):
    """Join kept lines into logical paragraphs. Lines that start with a bullet marker or a digit-dot start a new paragraph."""
    paras = []
    cur = ''
    def flush():
        nonlocal cur
        if cur.strip(): paras.append(re.sub(r'\s+', ' ', cur).strip())
        cur = ''
    for s in kept:
        if re.match(r'^[.•●▪]\s*', s) or re.match(r'^o\s+[A-Z]', s):
            flush()
            cur = re.sub(r'^[.•●▪]\s*|^o\s+', '• ', s)
            # bullets are single paragraph entries; continue collecting continuation lines
            continue
        if re.match(r'^\d{1,2}\.\s*[A-Z(]', s) or re.match(r'^\d{1,2}\.\d', s):
            flush(); cur = s; continue
        if cur.startswith('• '):
            # bullet continuation: keep in same bullet
            cur += ' ' + s
        elif cur == '':
            cur = s
        elif cur.rstrip().endswith(('.', ':', ';')) and re.match(r'^[A-Z(]', s) and len(cur) > 330:
            # likely a new topic paragraph whose margin number was displaced by OCR
            flush(); cur = s
        else:
            cur += ' ' + s
    flush()
    # split paragraphs at inline numbered points (e.g. " ... automation. 10. Cell structure ...")
    out = []
    for p in paras:
        if p.startswith('• '):
            out.append(p); continue
        parts = re.split(r'\s+(?=(\d{1,2})\.\s+[A-Z(])', p)
        # re.split with capturing group returns [text, num, text, num, ...] -> rebuild
        if len(parts) == 1:
            out.append(p); continue
        out.append(parts[0].strip())
        i = 1
        while i < len(parts):
            num = parts[i]; txt = parts[i + 1]
            out.append('%s. %s' % (num, txt.strip()))
            i += 2
    return [p for p in out if p]

def structure(paras):
    units = []
    pre = []
    for p in paras:
        if p.startswith('• '):
            if units: units[-1]['body'].append({'type': 'bullet', 'text': p[2:].strip()})
            else: pre.append({'type': 'bullet', 'text': p[2:].strip()})
            continue
        m2 = re.match(r'^(\d{1,2}(?:\.\d{1,2})+)', p)
        m = re.match(r'^(\d{1,2})\.\s+(.+)$', p)
        if m and not m2:
            units.append({'num': int(m.group(1)), 'heading': None, 'text': m.group(2).strip(), 'body': []})
            continue
        if units:
            # does it start with sub-number?
            m2 = re.match(r'^(\d{1,2}\.\d{1,2}(?:\.\d{1,2})*)\s*(.+)$', p)
            if m2:
                units[-1]['body'].append({'type': 'sub', 'num': m2.group(1), 'text': m2.group(2).strip()})
            else:
                units[-1]['body'].append({'type': 'para', 'text': p})
        else:
            pre.append({'type': 'para', 'text': p})
    return pre, units

result = {'source_pdf': 'T3T4_Syllabus_English.pdf', 'official_om': 'F. No. TS-19(6)/2024-Estt.IV (E-332924) dated 28.09.2026', 'groups': []}
for g in GROUPS:
    kept = body_text(g)
    paras = paragraphs(kept)
    pre, units = structure(paras)
    gg = dict(g); gg['pre'] = pre; gg['units'] = units
    result['groups'].append(gg)
    chars = sum(len(u['text']) + sum(len(b['text']) for b in u['body']) for u in units) + sum(len(b['text']) for b in pre)
    print(g['code'], g['short'], '| units', len(units), '| nums', [u['num'] for u in units], '| pre', len(pre), '| chars', chars)
json.dump(result, open(os.path.join(ROOT, '_research', 'syllabus_clean.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

md = ['# ICAR-ASRB Centralized Combined Examination 2026 — Official Syllabus (Cleaned Searchable Transcription)', '',
      '**Source:** Official English syllabus PDF dated 28.09.2026 (ICAR OM F. No. TS-19(6)/2024-Estt.IV (E-332924)); downloaded from https://asrb.gov.in/asset/pdf/netSyllabus/T3T4%20Syllabus.pdf',
      '', '> This is a cleaned, searchable transcription generated from the OCR text layer of the official PDF. Obvious OCR artefacts were corrected where identifiable. The official PDF (saved alongside this file) remains authoritative. Numbers that the OCR had displaced to page margins may be misnumbered; topic text is preserved.', '']
for gg in result['groups']:
    md.append('\n## Functional Group (%s): %s' % (gg['code'], gg['name']))
    md.append('*T-3 vacancies: %d (%s) | T-4 vacancies: %d (%s)*\n' % (gg['t3'], gg['t3_breakup'], gg['t4'], gg['t4_breakup']))
    for b in gg['pre']:
        if b['type'] == 'bullet': md.append('- ' + b['text'])
        else: md.append(b['text'] + '\n')
    for u in gg['units']:
        md.append('\n### %d. %s\n' % (u['num'], u['text']))
        for b in u['body']:
            if b['type'] == 'bullet': md.append('- ' + b['text'])
            elif b['type'] == 'sub': md.append('**%s** %s\n' % (b['num'], b['text']))
            else: md.append(b['text'] + '\n')
open(os.path.join(ROOT, '_research', 'syllabus_clean.md'), 'w', encoding='utf-8').write('\n'.join(md))
print('md chars', len('\n'.join(md)))
