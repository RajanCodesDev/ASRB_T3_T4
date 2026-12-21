# -*- coding: utf-8 -*-
import io
p = 'build/quiz_save_result.py'
s = io.open(p, encoding='utf-8').read()
s = s.replace("    print('Topic %s -> DONE \\u2705  score %.1f%% (%d/%d)' % (tid, score, correct, total))",
              "    print('Topic %s -> DONE [OK]  score %.1f%% (%d/%d)' % (tid, score, correct, total))")
s = s.replace("    print('Progress: %d done \\u2705  |  %d pending \\U0001f534  (of %d total)' % (len(done), len(pending), len(prog['topics'])))",
              "    print('Progress: %d done [OK]  |  %d pending [LEFT]  (of %d total)' % (len(done), len(pending), len(prog['topics'])))")
io.open(p, 'w', encoding='utf-8').write(s)
print('patched')
# verify
import subprocess
print('done' if 'DONE [OK]' in io.open(p,encoding='utf-8').read() else 'MISSING')
