# -*- coding: utf-8 -*-
import io
p = 'build/content_mcq_prelims.py'
s = io.open(p, encoding='utf-8').read()
# remove coffee question
a = s.index(' ("Which of the following is the largest producer of coffee in India?"')
b = s.index('\n]\n\nENGLISH', a)
s = s[:a].rstrip() + s[b:]
# fix options typo
s = s.replace('["Rs. 320 m2", "340 m2", "360 m2", "380 m2"]', '["320 m2", "340 m2", "360 m2", "380 m2"]')
# add cuboid diagonal question after the rectangle diagonal question
anchor = ' ("The angles of a triangle are in the ratio 2 : 3 : 4. The largest angle is:"'
add = ' ("The length of the diagonal of a cuboid with dimensions 3 cm, 4 cm and 12 cm is:", ["11 cm", "12 cm", "13 cm", "15 cm"], 2, "Diagonal = square root of (3^2 + 4^2 + 12^2) = square root of (9 + 16 + 144) = square root of 169 = 13 cm."),\n'
assert anchor in s and add not in s
s = s.replace(anchor, add + anchor)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
