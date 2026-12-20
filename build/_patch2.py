# -*- coding: utf-8 -*-
import io
p = 'build/gen_pyq.py'
s = io.open(p, encoding='utf-8').read()
a = s.index('extra = [')
b = s.index(']\nassert nA + len(extra) == 100')
new = '''extra = [
 ('Prelims GK', 'Environment and ecology: ecosystem, biodiversity, pollution, climate change and conventions (UNFCCC, CBD, Ramsar, CITES, Montreal)'),
 ('Prelims GK', 'Current affairs of the last 12 months (national, international, sports, awards, agriculture)'),
 ('Prelims English', 'Reading comprehension passages (explicit in the 2026 syllabus; absent in the 2016 paper)'),
 ('Prelims English', 'Sentence rearrangement, para jumbles and odd-sentence questions'),
 ('Prelims Quant', 'Data interpretation (tables, bar charts, pie charts, line graphs) and basic statistics (mean, median, mode, SD)'),
 ('Prelims Quant', 'Trigonometry: ratios, identities, heights and distances'),
 ('Prelims Quant', 'Boats and streams, pipes and cisterns, mixtures and alligation, partnership'),
 ('Prelims General Agriculture', 'Horticulture: fruits, vegetables, plantation crops and spices (2026 syllabus block)'),
 ('Prelims General Agriculture', 'Acts and regulatory bodies: Seeds Act 1966, PPV&FR Act 2001, FCO 1985, Insecticides Act 1968, FSSAI'),
'''
s = s[:a] + new + s[b:]
old = 'Their inclusion here is a **syllabus-coverage recommendation**, not a frequency finding. Mains group topics are listed only at the block level; see the official syllabus PDF for unit-wise detail and `08_STUDY_MATERIAL/T3_Technical` or `T4_Technical` for notes.'
new2 = 'Their inclusion here is a **syllabus-coverage recommendation**, not a frequency finding. The Mains functional-group papers (Groups A-J, 100 questions each) have **no PYQ evidence at all** - the 2016 paper had no Mains stage - so they are not listed as ranked topics here; use the official syllabus PDF, the topic-block lists in `08_STUDY_MATERIAL/T3_Technical` or `T4_Technical`, and the 30-day plan.'
assert old in s
s = s.replace(old, new2)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
