# -*- coding: utf-8 -*-
import io
p = 'build/gen_pyq.py'
s = io.open(p, encoding='utf-8').read()
rep = {
"**Reading:** Geography (5) and Polity (4) together supplied 9 of 20 GK questions; the rest were one question each from history, economy, science, static/current affairs, sports, literature and agriculture-GK. Current-affairs-type questions were tied to 2016 (RBI Governor, Dadasaheb Phalke Award, NITI Aayog chairperson, Telangana capital), so they cannot be reused as facts for 2026 - only the *pattern* (who holds a post now, which award, which capital) transfers.":
"**Reading:** Geography (5) and Polity (3) together supplied 8 of 20 GK questions; History, Static GK, Economy and Sports contributed 2 each, and agriculture GK, general science, current affairs and literature 1 each. Current-affairs-type questions were tied to 2016 (RBI Governor, Dadasaheb Phalke Award, NITI Aayog chairperson, Telangana capital), so they cannot be reused as facts for 2026 - only the *pattern* (who holds a post now, which award, which capital) transfers.",
"**Reading:** vocabulary (synonym, antonym, one-word substitution, fill-in-the-blank, word meaning) and grammar (voice, articles, phrasal verbs, error spotting) dominated; there was **no reading comprehension passage** in the 2016 Part I English section. The 2026 official syllabus explicitly lists comprehension, so do not infer \"no comprehension\" for 2026.":
"**Reading:** grammar (9) and vocabulary (8) dominated, with spelling (2) and one idiom question; there was **no reading comprehension passage** in the 2016 Part I English section. The 2026 official syllabus explicitly lists comprehension, so do not infer \"no comprehension\" for 2026.",
"**Reading:** arithmetic for commercial aptitude dominated - profit and loss (5), time/speed/distance (2), time and work (2), interest (2), percentage (2), mensuration (2), number system (3) and simplification (2). No trigonometry, no statistics/data interpretation in this 2016 paper, although both are in the 2026 syllabus.":
"**Reading:** arithmetic for commercial aptitude dominated - profit and loss (4) was the largest area, followed by number system (3), then simplification, percentage, mensuration, time and work, time/speed/distance and interest (2 each) and ratio and proportion (1). No trigonometry, no statistics/data interpretation in this 2016 paper, although both are in the 2026 syllabus.",
"**Reading:** in the 2016 paper, plant protection (5), biotechnology (5, including embryo culture in Part II), genetics (3), plant breeding (3), dairy science (2, plus ice cream in Part I counted under dairy), ecology (2) and soil/nutrition (2) were the recurring technical areas among the 40 agriculture questions. The 2026 General Agriculture syllabus is far broader (7 blocks) and the Mains paper for Group A is a 100-question paper - this 2016 distribution is only a historical snapshot.":
"**Reading:** in the 2016 paper, biotechnology (6: five in Part I including the host-bacterium question, plus embryo culture in Part II), plant pathology (4), plant breeding (3), genetics (3), ecology (2), dairy science (2: ice-cream emulsifier and cheese eye formation) and entomology (2) were the recurring technical areas among the 40 agriculture questions; the remaining 18 questions were spread one each over 18 other areas. The 2026 General Agriculture syllabus is far broader (7 blocks) and the Mains paper for Group A is a 100-question paper - this 2016 distribution is only a historical snapshot.",
"- **Supported:** within this 2016 paper, the most-represented fine topics were profit and loss (4 questions), fund": "PLACEHOLDER",
}
# handle the long 'Supported' paragraph separately by locating its line
lines = s.split('\n')
out = []
for ln in lines:
    if ln.startswith('- **Supported:** within this 2016 paper'):
        ln = "- **Supported:** within this 2016 paper, the most-represented fine topics were profit and loss (4 questions) and biotechnology (6 questions, including the embryo-culture question in Part II); plant pathology (4), plant breeding (3), genetics (3, including the gene-term question repeated in Part I and Part II), number system (3), ecology (2), dairy science (2), entomology (2), time and work (2), time-speed-distance (2), interest (2), percentage (2), mensuration (2), articles (2), active-to-passive voice (2) and fundamental rights (2) followed. Geography appeared in 5 questions but spread over 5 different fine topics (minerals, physiography, states, peaks, boundaries), and vocabulary in 8 questions spread over synonyms, antonyms, one-word substitution, fill-in-the-blank and word meaning."
    out.append(ln)
s = '\n'.join(out)
for a, b in rep.items():
    if a == "- **Supported:** within this 2016 paper, the most-represented fine topics were profit and loss (4 questions), fund":
        continue
    if a not in s:
        print('MISSING:', a[:70])
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(s)
print('patched')
