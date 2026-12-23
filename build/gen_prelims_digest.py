# -*- coding: utf-8 -*-
"""Build (or rebuild) a dated Prelims Revision Digest PDF from its JSON source.

Usage:
    python build/gen_prelims_digest.py 2026-12-24     # build/refresh that date's PDF
    python build/gen_prelims_digest.py --latest       # newest source file

Same-date additions: append a new object to "entries" in
14_PRELIMS_REVISION_DIGEST/source/<YYYY-MM-DD>.json and re-run this script.
The new entry is rendered at the END of the same PDF (existing pages are kept in order).
A new date always gets a new source JSON and a new PDF file.
"""
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docgen import build_pdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIGEST_DIR = os.path.join(ROOT, 'ICAR_ASRB_2026_COMPLETE_PREPARATION', '14_PRELIMS_REVISION_DIGEST')
SRC_DIR = os.path.join(DIGEST_DIR, 'source')

TOP_NOTE = ('ICAR-ASRB 2026 (T-3 & T-4) Prelims Revision Digest | Daily error review + syllabus-linked reading | '
            'Original AI-assisted notes, not an official ASRB/ICAR publication')


def load_source(date_str):
    path = os.path.join(SRC_DIR, date_str + '.json')
    with io.open(path, encoding='utf-8') as f:
        return json.load(f)


def to_block(b):
    """Convert JSON list block into the tuple form expected by docgen.build_pdf."""
    if not isinstance(b, list) or not b:
        raise ValueError('bad block: %r' % (b,))
    kind = b[0]
    if kind == 'table':
        data = b[1]
        widths = b[2] if len(b) > 2 else None
        fs = b[3] if len(b) > 3 else 8.0
        return ('table', data, widths, fs)
    if kind == 'bullets':
        return ('bullets', b[1])
    if kind == 'numbers':
        return ('numbers', b[1])
    if kind == 'spacer':
        return ('spacer', b[1])
    if kind == 'pagebreak':
        return ('pagebreak',)
    if kind in ('h1', 'h2', 'h3', 'p', 'small', 'note', 'callout'):
        return (kind, b[1])
    raise ValueError('unknown block kind: %s' % kind)


def build(date_str):
    data = load_source(date_str)
    assert data['date'] == date_str, 'date mismatch in source JSON'
    entries = data['entries']
    assert entries, 'no entries in source JSON'

    title = data['title']
    subtitle = data.get('subtitle', '')
    blocks = [('callout', data.get('how_to_read',
        '**How to read this digest:** 30-40 minutes. First read the error map, then study the four focus zones '
        '(Agriculture, GK, English, QA) with their formula/fact tables, then the syllabus-linked reading section, '
        'and finish with the self-test (answers at the end).'))]

    for i, e in enumerate(entries):
        eblocks = [to_block(b) for b in e['blocks']]
        if i == 0:
            blocks.extend(eblocks)
        else:
            blocks.append(('pagebreak',))
            blocks.append(('h1', 'APPENDED UPDATE %d - %s' % (i, e.get('label', 'Update'))))
            blocks.append(('small', 'Appended on %s to this same-date edition. Earlier sections above are unchanged; '
                                     'this update continues at the end of the PDF.' % e.get('added_at', date_str)))
            blocks.extend(eblocks)

    pages_note = 'Edition date: %s | Entries in this file: %d (same-date updates are appended at the end)' % (
        date_str, len(entries))
    blocks.insert(1, ('small', pages_note))

    out_pdf = os.path.join(DIGEST_DIR, data.get('file_stem', 'Prelims_Revision_Digest_' + date_str) + '.pdf')
    build_pdf(out_pdf, title, blocks, subtitle=subtitle, cover=True, top_note=TOP_NOTE)

    # page count + sanity check
    try:
        import fitz
        doc = fitz.open(out_pdf)
        pages = doc.page_count
        doc.close()
    except Exception as exc:  # pragma: no cover
        pages = '?'
        print('WARN could not count pages:', exc)
    print('WROTE %s | entries=%d pages=%s' % (out_pdf, len(entries), pages))
    return out_pdf


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: gen_prelims_digest.py <YYYY-MM-DD> | --latest')
        sys.exit(1)
    arg = sys.argv[1]
    if arg == '--latest':
        files = sorted(f for f in os.listdir(SRC_DIR) if f.endswith('.json'))
        if not files:
            print('No source JSON found in', SRC_DIR); sys.exit(1)
        arg = files[-1][:-5]
    build(arg)
