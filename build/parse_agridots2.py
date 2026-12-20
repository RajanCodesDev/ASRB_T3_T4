# -*- coding: utf-8 -*-
"""Re-parse the third-party AgriDots 2016 reconstruction cleanly: stems, options, sections, key."""
import re, json, io, sys
sys.stdout.reconfigure(encoding='utf-8')
t = io.open('_research/agridots_t3_2016.txt', encoding='utf-8').read().replace('\ufffd', '-')
qarea = t[:t.index('\nAnswer Key\n')]
keyarea = t[t.index('\nAnswer Key\n'):t.index('\nAnswers with Explanations\n')]
expl = t[t.index('\nAnswers with Explanations\n'):]

HEADS = ['General Knowledge', 'General English', 'Quantitative Aptitude', 'General Agriculture',
         'Part II: Library Science (Code 02)', 'Part II: Engineering/Workshop (Code 03)']
lines = qarea.split('\n')
qs = []
sec = None
cur = None
for raw in lines:
    l = raw.strip()
    if not l:
        continue
    if l in HEADS:
        if cur:
            qs.append(cur); cur = None
        sec = l
        continue
    m = re.match(r'^(\d{1,3})\.\s*(.*)$', l)
    if m and 1 <= int(m.group(1)) <= 130:
        if cur:
            qs.append(cur)
        cur = {'n': int(m.group(1)), 'section': sec, 'stem': m.group(2).strip(), 'options': []}
        continue
    if cur is None:
        continue
    mo = re.match(r'^\(([A-D])\)\s*(.*)$', l)
    if mo:
        cur['options'].append(mo.group(1) + ') ' + mo.group(2).strip())
    elif len(cur['options']) == 0:
        cur['stem'] = (cur['stem'] + ' ' + l).strip()
    else:
        cur['options'][-1] += ' ' + l
if cur:
    qs.append(cur)

# key
key = {}
seq = []
for raw in keyarea.split('\n'):
    l = raw.strip()
    if re.fullmatch(r'\d{1,3}', l):
        seq.append(int(l))
    elif re.fullmatch(r'[A-D]', l) and seq:
        key[seq.pop(0)] = l
# explanations first line: "1. (A) Virender Sehwag - ..."
for q in qs:
    q['key'] = key.get(q['n'], '')
print('questions:', len(qs), 'keys:', len(key), 'missing key:', [q['n'] for q in qs if not q['key']])
from collections import Counter
print(Counter(q['section'] for q in qs))
print(Counter(len(q['options']) for q in qs))
json.dump(qs, io.open('_research/agridots_questions_v2.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
for q in qs:
    if q['n'] in (60, 61, 100, 101, 115, 116):
        print(q['n'], q['section'], '|', q['stem'][:90], '|', q['options'][:2], '|', q['key'])
