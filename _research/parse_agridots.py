import re, sys, json
sys.stdout.reconfigure(encoding='utf-8')
t = open('_research/agridots_t3_2016.txt', encoding='utf-8').read()
# question area is from start to 'Answer Key\n'
qarea = t[:t.index('\nAnswer Key\n')]
lines = qarea.split('\n')
marks = []
for i, l in enumerate(lines):
    ls = l.strip()
    if ls in ('General Knowledge', 'General English', 'Quantitative Aptitude', 'Part II: Library Science (Code 02)', 'Part II: Engineering/Workshop (Code 03)', 'Part I and Agriculture group (Code 01)'):
        marks.append((i, ls))
print(marks)
# find question starts: line begins with number followed by '.' and space, next lines question text
qs = []
cur = None
for i, l in enumerate(lines):
    m = re.match(r'^(\d{1,3})\.\s*(.*)$', l.strip())
    if m and 1 <= int(m.group(1)) <= 130:
        if cur:
            qs.append(cur)
        cur = {'n': int(m.group(1)), 'line': i, 'text': m.group(2)}
    elif cur is not None and len(cur['text']) < 200 and l.strip() and not re.match(r'^\([A-D]\)', l.strip()):
        cur['text'] += ' ' + l.strip()
if cur:
    qs.append(cur)
print('found', len(qs))
# assign section
sec = []
for q in qs:
    secname = None
    for i, name in marks:
        if i < q['line']:
            secname = name
    q['section'] = secname
from collections import Counter
print(Counter(q['section'] for q in qs))
json.dump(qs, open('_research/agridots_questions.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
for q in qs:
    if q['n'] <= 100:
        print(q['n'], '|', (q['section'] or '')[:12], '|', q['text'][:150])
