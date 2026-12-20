from PIL import Image
import os
src = r'_research/scan_small'
groups = [(2, 3, 4, 5), (6, 7, 8, 9), (10, 11, 12, 13), (14, 15, 16, 17)]
for gi, g in enumerate(groups):
    ims = [Image.open(os.path.join(src, 'p%02d.png' % n)) for n in g]
    w, h = ims[0].size
    sheet = Image.new('RGB', (w * 2, h * 2), 'white')
    for k, im in enumerate(ims):
        sheet.paste(im, ((k % 2) * w, (k // 2) * h))
    sheet.save(os.path.join(src, 'sheet%d.png' % (gi + 1)))
    print('sheet', gi + 1, sheet.size)
