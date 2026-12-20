import sys, os, json, pymupdf
for p in sys.argv[1:]:
    try:
        d=pymupdf.open(p)
        txt='\n'.join(pg.get_text() for pg in d)
        print('='*80)
        print(os.path.basename(p), 'pages=', d.page_count, 'chars=', len(txt), 'meta=', d.metadata.get('title'))
        print(txt[:2500])
    except Exception as e:
        print('ERR', p, e)
