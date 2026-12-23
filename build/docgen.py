# -*- coding: utf-8 -*-
"""Shared PDF/Markdown rendering helpers (ReportLab)."""
import os, re, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, KeepTogether, ListFlowable, ListItem)

NAVY = colors.HexColor('#12355B')
GREEN = colors.HexColor('#1F6F43')
AMBER = colors.HexColor('#B26A00')
RED = colors.HexColor('#A61B1B')
GREY = colors.HexColor('#5A6470')
LIGHT = colors.HexColor('#EEF3F8')
LIGHT2 = colors.HexColor('#F6F8FA')
BORDER = colors.HexColor('#C9D3DE')

FONT = 'Helvetica'
FONT_B = 'Helvetica-Bold'

def esc(t):
    t = t.replace('₹', 'Rs. ').replace('\u2011', '-').replace('\u00a0', ' ')
    t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    return t

def inline(t):
    t = esc(t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'`(.+?)`', r'<font face="Courier">\1</font>', t)
    return t

STY = {}
STY['title'] = ParagraphStyle('title', fontName=FONT_B, fontSize=20, leading=24, textColor=NAVY, spaceAfter=4)
STY['subtitle'] = ParagraphStyle('subtitle', fontName=FONT, fontSize=10.5, leading=14, textColor=GREY, spaceAfter=8)
STY['h1'] = ParagraphStyle('h1', fontName=FONT_B, fontSize=14, leading=17, textColor=NAVY, spaceBefore=10, spaceAfter=5)
STY['h2'] = ParagraphStyle('h2', fontName=FONT_B, fontSize=11.5, leading=14.5, textColor=GREEN, spaceBefore=8, spaceAfter=3)
STY['h3'] = ParagraphStyle('h3', fontName=FONT_B, fontSize=10, leading=13, textColor=NAVY, spaceBefore=6, spaceAfter=2)
STY['p'] = ParagraphStyle('p', fontName=FONT, fontSize=9.4, leading=13.2, textColor=colors.HexColor('#1B1F24'), spaceAfter=4.5, alignment=TA_LEFT)
STY['small'] = ParagraphStyle('small', fontName=FONT, fontSize=8, leading=10.5, textColor=GREY, spaceAfter=3)
STY['bullet'] = ParagraphStyle('bullet', parent=STY['p'], leftIndent=10, bulletIndent=2, spaceAfter=2.5)
STY['note'] = ParagraphStyle('note', fontName=FONT, fontSize=8.8, leading=12, textColor=colors.HexColor('#3A2A00'), backColor=colors.HexColor('#FFF6DD'), borderColor=colors.HexColor('#E8C56B'), borderWidth=0.6, borderPadding=5, spaceBefore=4, spaceAfter=7)
STY['callout'] = ParagraphStyle('callout', fontName=FONT, fontSize=9.2, leading=12.6, textColor=colors.HexColor('#0E2A47'), backColor=LIGHT, borderColor=colors.HexColor('#9FB6CF'), borderWidth=0.6, borderPadding=6, spaceBefore=4, spaceAfter=8)
STY['quote'] = ParagraphStyle('quote', parent=STY['p'], textColor=GREY, leftIndent=10, borderPadding=0)

def footer_factory(title, top_note=None):
    note = top_note or 'ICAR-ASRB Centralized Combined Examination 2026 (T-3 & T-4) | Research status as on 20 December 2026'
    def on_page(canv, doc):
        canv.saveState()
        w, h = A4
        canv.setStrokeColor(BORDER); canv.setLineWidth(0.5)
        canv.line(16 * mm, 13 * mm, w - 16 * mm, 13 * mm)
        canv.setFont(FONT, 7.4); canv.setFillColor(GREY)
        short = title if len(title) <= 95 else title[:92] + '...'
        canv.drawString(16 * mm, 9 * mm, short)
        canv.drawRightString(w - 16 * mm, 9 * mm, 'Page %d' % doc.page)
        canv.setFont(FONT, 7.2)
        canv.drawString(16 * mm, h - 10 * mm, note)
        canv.setStrokeColor(BORDER); canv.line(16 * mm, h - 11.5 * mm, w - 16 * mm, h - 11.5 * mm)
        canv.restoreState()
    return on_page

def build_pdf(path, title, blocks, subtitle=None, cover=True, top_note=None):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm, topMargin=17 * mm, bottomMargin=17 * mm,
                          title=title, author='ICAR-ASRB 2026 Preparation Repository (offline research compilation)',
                          subject='Centralized Combined Examination 2026 - Technical Assistant (T-3) and Senior Technical Assistant (T-4)')
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='normal')
    doc.addPageTemplates([PageTemplate(id='main', frames=[frame], onPage=footer_factory(title, top_note))])
    story = []
    if cover:
        story.append(Paragraph(inline(title), STY['title']))
        if subtitle:
            story.append(Paragraph(inline(subtitle), STY['subtitle']))
        story.append(Spacer(1, 2 * mm))
    avail_w = doc.width
    for b in blocks:
        kind = b[0]
        if kind == 'h1':
            story.append(Paragraph(inline(b[1]), STY['h1']))
        elif kind == 'h2':
            story.append(Paragraph(inline(b[1]), STY['h2']))
        elif kind == 'h3':
            story.append(Paragraph(inline(b[1]), STY['h3']))
        elif kind == 'p':
            story.append(Paragraph(inline(b[1]), STY['p']))
        elif kind == 'small':
            story.append(Paragraph(inline(b[1]), STY['small']))
        elif kind == 'note':
            story.append(Paragraph(inline(b[1]), STY['note']))
        elif kind == 'callout':
            story.append(Paragraph(inline(b[1]), STY['callout']))
        elif kind == 'bullets':
            items = [ListItem(Paragraph(inline(x), STY['bullet']), leftIndent=11, value=None) for x in b[1]]
            story.append(ListFlowable(items, bulletType='bullet', start='circle', bulletFontSize=5, leftIndent=11, bulletOffsetY=-1))
            story.append(Spacer(1, 1.5 * mm))
        elif kind == 'numbers':
            items = [ListItem(Paragraph(inline(x), STY['bullet']), leftIndent=14) for x in b[1]]
            story.append(ListFlowable(items, bulletType='1', bulletFontName=FONT, bulletFontSize=8.5, leftIndent=14))
            story.append(Spacer(1, 1.5 * mm))
        elif kind == 'table':
            data = b[1]
            widths = b[2] if len(b) > 2 and b[2] else None
            fontsize = b[3] if len(b) > 3 and b[3] else 8.2
            ncol = max(len(r) for r in data)
            if widths:
                tot = sum(widths)
                cw = [w / tot * avail_w for w in widths]
            else:
                cw = [avail_w / ncol] * ncol
            tdata = []
            for ri, row in enumerate(data):
                r = list(row) + [''] * (ncol - len(row))
                st = ParagraphStyle('th', fontName=FONT_B, fontSize=fontsize, leading=fontsize + 2.0, textColor=colors.white)
                sc = ParagraphStyle('tc', fontName=FONT, fontSize=fontsize, leading=fontsize + 2.0, textColor=colors.HexColor('#1B1F24'))
                tdata.append([Paragraph(inline(str(c)), st if ri == 0 else sc) for c in r])
            t = Table(tdata, colWidths=cw, repeatRows=1)
            ts = [('BACKGROUND', (0, 0), (-1, 0), NAVY), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                  ('GRID', (0, 0), (-1, -1), 0.4, BORDER), ('LEFTPADDING', (0, 0), (-1, -1), 4), ('RIGHTPADDING', (0, 0), (-1, -1), 4),
                  ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]
            for ri in range(1, len(tdata)):
                if ri % 2 == 0:
                    ts.append(('BACKGROUND', (0, ri), (-1, ri), LIGHT2))
            t.setStyle(TableStyle(ts))
            story.append(Spacer(1, 1 * mm)); story.append(t); story.append(Spacer(1, 3 * mm))
        elif kind == 'spacer':
            story.append(Spacer(1, b[1] * mm))
        elif kind == 'pagebreak':
            story.append(PageBreak())
    doc.build(story)
    return path

# ---------------- lightweight markdown -> blocks ----------------
def md_to_blocks(md):
    blocks = []
    lines = md.replace('\r\n', '\n').split('\n')
    i = 0
    para = []
    def flushp():
        nonlocal para
        if para:
            txt = ' '.join(x.strip() for x in para)
            txt = re.sub(r'\s+', ' ', txt)
            blocks.append(('p', txt))
            para = []
    while i < len(lines):
        l = lines[i]
        s = l.strip()
        if not s:
            flushp(); i += 1; continue
        if s.startswith('```'):
            flushp(); i += 1
            code = []
            while i < len(lines) and not lines[i].strip().startswith('```'):
                code.append(lines[i]); i += 1
            i += 1
            for c in code:
                blocks.append(('small', c.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')))
            continue
        if s.startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s:\-|]+\|$', lines[i + 1].strip()):
            flushp()
            rows = []
            header = [c.strip() for c in s.strip('|').split('|')]
            rows.append(header)
            i += 2
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')])
                i += 1
            blocks.append(('table', rows))
            continue
        if s.startswith('#### '):
            flushp(); blocks.append(('h3', s[5:])); i += 1; continue
        if s.startswith('### '):
            flushp(); blocks.append(('h3', s[4:])); i += 1; continue
        if s.startswith('## '):
            flushp(); blocks.append(('h2', s[3:])); i += 1; continue
        if s.startswith('# '):
            flushp(); blocks.append(('h1', s[2:])); i += 1; continue
        if s.startswith('> '):
            flushp(); blocks.append(('note', s[2:])); i += 1; continue
        if s.startswith('! '):
            flushp(); blocks.append(('callout', s[2:])); i += 1; continue
        if s.startswith('---') and set(s) <= set('- '):
            flushp(); blocks.append(('spacer', 2)); i += 1; continue
        if s.startswith('- ') or s.startswith('* '):
            flushp(); items = []
            while i < len(lines) and (lines[i].strip().startswith('- ') or lines[i].strip().startswith('* ')):
                items.append(lines[i].strip()[2:]); i += 1
                while i < len(lines) and lines[i].startswith('  ') and lines[i].strip() and not lines[i].strip().startswith('- '):
                    items[-1] += ' ' + lines[i].strip(); i += 1
            blocks.append(('bullets', items)); continue
        m = re.match(r'^(\d+)\.\s+(.*)$', s)
        if m:
            flushp(); items = []
            while i < len(lines):
                mm = re.match(r'^(\d+)\.\s+(.*)$', lines[i].strip())
                if not mm: break
                items.append(mm.group(2)); i += 1
                while i < len(lines) and lines[i].startswith('  ') and lines[i].strip() and not re.match(r'^\d+\.\s', lines[i].strip()):
                    items[-1] += ' ' + lines[i].strip(); i += 1
            blocks.append(('numbers', items)); continue
        para.append(s); i += 1
    flushp()
    return blocks

def render_md(md, pdf_path, md_path=None, title=None, subtitle=None, cover=True):
    if md_path:
        os.makedirs(os.path.dirname(md_path), exist_ok=True)
        open(md_path, 'w', encoding='utf-8').write(md)
    blocks = md_to_blocks(md)
    build_pdf(pdf_path, title or (blocks[0][1] if blocks and blocks[0][0] == 'h1' else 'Document'), blocks, subtitle=subtitle, cover=cover)
    return pdf_path
