import sqlite3, os, json, sys
sys.stdout.reconfigure(encoding='utf-8')
p = os.path.expandvars(r'%USERPROFILE%\.local\share\opencode\opencode.db')
c = sqlite3.connect('file:' + p + '?mode=ro', uri=True)
sid = 'ses_d6c1aa5d2ffdOJ80kSqdfogCG5'
rows = c.execute("select id, data from session_message where session_id=? and type='user' order by seq", (sid,)).fetchall()
out = []
for mid, data in rows:
    d = json.loads(data)
    out.append('=== USER MSG %s ===\n%s\n' % (mid, d.get('text', '')))
open('_research/original_prompt.txt', 'w', encoding='utf-8').write('\n'.join(out))
print(len(rows), sum(len(x) for x in out))
