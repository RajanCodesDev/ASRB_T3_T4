# -*- coding: utf-8 -*-
import io
p = 'build/validate.py'
s = io.open(p, encoding='utf-8').read()
a = '**Totals:** %d files, %.2f MB.'
assert a in s
s = s.replace(a, '**Totals:** @@NFILES@@ files, @@SIZEMB@@ MB.')
b = "''' % (len(files), total_size / 1048576.0)"
assert b in s
s = s.replace(b, "'''.replace('@@NFILES@@', str(len(files))).replace('@@SIZEMB@@', '%.2f' % (total_size / 1048576.0))")
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
