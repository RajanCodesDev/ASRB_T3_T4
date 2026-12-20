import pymupdf, sys, os, json
sys.stdout.reconfigure(encoding='utf-8')
os.makedirs('_research/pages', exist_ok=True)
for name in ['T3T4_Syllabus_English', 'asrb_notif_66', 'T3T4_Syllabus_Hindi', 'asrb_notif_f9']:
    d = pymupdf.open('_research/incoming/%s.pdf' % name)
    out = []
    for i, p in enumerate(d):
        t = p.get_text()
        out.append('\n\n######## PAGE %d ########\n' % (i + 1) + t)
    open('_research/pages/%s_pages.txt' % name, 'w', encoding='utf-8').write(''.join(out))
    print(name, len(d), 'pages')
