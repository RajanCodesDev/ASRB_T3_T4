# -*- coding: utf-8 -*-
import os, sys, io, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = os.path.join(ROOT, 'ICAR_ASRB_2026_COMPLETE_PREPARATION', 'QUIZ_SYSTEM')
PROG = os.path.join(Q, 'progress.json')
TOPICS_MD = os.path.join(Q, 'syllabus_topics.md')

p1_topics = [
 {
  'id': 'P1-GK',
  'group': 'P1',
  'group_name': 'Preliminary (Paper 1) - Common to T-3 and T-4',
  'kind': 'preliminary-subject',
  'seq': 1,
  'title': 'General Knowledge - current events (national and international), history, geography, polity, economy, scientific discoveries and inventions, arts, culture, sports, governance, etc.',
  'full_text': 'General Knowledge: current events of national and international importance; history of India and Indian national movement; Indian and world geography - physical, social, economic; Indian polity and governance - constitution, political system, panchayati raj, public policy, rights issues; economic and social development - sustainable development, poverty, inclusion, demographics, social sector initiatives; general issues on environmental ecology, biodiversity and climate change; general science and scientific developments and inventions; arts, culture, literature, sports and awards; important organisations, institutions and their mandates.',
  'status': 'pending',
 },
 {
  'id': 'P1-ENG',
  'group': 'P1',
  'group_name': 'Preliminary (Paper 1) - Common to T-3 and T-4',
  'kind': 'preliminary-subject',
  'seq': 2,
  'title': 'General English - grammar, vocabulary, comprehension and usage at the level expected of a graduate.',
  'full_text': 'General English: grammar (tenses, articles, prepositions, voice, narration, subject-verb agreement, error spotting, sentence improvement); vocabulary (synonyms, antonyms, one-word substitution, idioms and phrases, spelling); comprehension passages; sentence completion and rearrangement; common usage and collocations.',
  'status': 'pending',
 },
 {
  'id': 'P1-QA',
  'group': 'P1',
  'group_name': 'Preliminary (Paper 1) - Common to T-3 and T-4',
  'kind': 'preliminary-subject',
  'seq': 3,
  'title': 'Quantitative Aptitude - arithmetic, algebra, geometry, trigonometry, statistics and data interpretation.',
  'full_text': 'Quantitative Aptitude: number system, simplification, HCF and LCM; percentage, ratio and proportion, averages, mixtures and allegations; profit and loss, discount, simple and compound interest; time and work, time, speed and distance, trains, boats and streams, pipes and cisterns; mensuration (2D and 3D), geometry, trigonometry; algebra; statistics, probability and data interpretation (tables, graphs, charts).',
  'status': 'pending',
 },
 {
  'id': 'P1-AGRI',
  'group': 'P1',
  'group_name': 'Preliminary (Paper 1) - Common to T-3 and T-4',
  'kind': 'preliminary-subject',
  'seq': 4,
  'title': 'General Agriculture - basics of agriculture and allied fields at general awareness level.',
  'full_text': 'General Agriculture: basics of agronomy, crops and cropping systems, soil science and soil fertility, plant breeding and genetics basics, plant pathology and entomology basics, horticulture, animal husbandry, fisheries, forestry and agroforestry, agricultural economics and extension, agricultural engineering and farm machinery, post-harvest technology, environment and ecology, current agricultural schemes and institutions (ICAR, KVK, etc.).',
  'status': 'pending',
 },
]

# update progress.json
with io.open(PROG, encoding='utf-8') as f:
    prog = json.load(f)
existing = {t['id'] for t in prog['topics']}
added = 0
for t in p1_topics:
    if t['id'] not in existing:
        prog['topics'].insert(0, t)  # prepend so Paper 1 topics appear first
        added += 1
prog['meta']['total_topics'] = len(prog['topics'])
io.open(PROG, 'w', encoding='utf-8').write(json.dumps(prog, indent=2, ensure_ascii=False))

# update syllabus_topics.md: add a Paper 1 section at top (after the header block)
with io.open(TOPICS_MD, encoding='utf-8') as f:
    md = f.read()
marker = '# Syllabus Topics — Quiz System Index\n'
section = '''# Syllabus Topics — Quiz System Index

> Each topic gets **15 quiz questions** of different kinds (see `kinds` in `progress.json`). Status: ✅ done (with score) / 🔴 pending. Update via the `/generate-test` skill.

## Paper 1 (Preliminary) — Common to T-3 and T-4 (4 subjects)

| # | Topic ID | Kind | Status | Title (syllabus scope) |
|---|---|---|---|---|
'''
for i, t in enumerate(p1_topics, 1):
    section += '| %d | `%s` | %s | 🔴 | %s |\n' % (i, t['id'], t['kind'], t['title'])
section += '\n'
# remove original header block up to first '## Group' or '## Paper'
import re
# replace from start to first '## Group ' with new section + keep rest after first group header
idx = md.find('## Group ')
if idx != -1:
    md = section + md[idx:]
else:
    md = section + md
io.open(TOPICS_MD, 'w', encoding='utf-8').write(md)

print('added', added, 'Paper-1 topics; total topics now', len(prog['topics']))
