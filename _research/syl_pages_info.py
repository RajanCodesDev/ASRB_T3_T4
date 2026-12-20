import pymupdf, sys
sys.stdout.reconfigure(encoding='utf-8')
d = pymupdf.open('_research/incoming/T3T4_Syllabus_English.pdf')
for i, p in enumerate(d):
    t = p.get_text().strip().split('\n')
    print('PAGE', i + 1, 'lines', len(t), 'chars', len(p.get_text()))
    for l in t[:6]:
        print('   |', l[:110])
