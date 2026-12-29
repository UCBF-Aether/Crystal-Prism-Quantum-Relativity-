#!/usr/bin/env python3
"""Build PAPER.pdf from PAPER.md with stamped page footer (two-pass so the
total page count in the stamp is exact)."""
import pathlib, sys
for _p in (pathlib.Path.home() / 'workspace' / '.pydeps',):
    if _p.is_dir() and str(_p) not in sys.path: sys.path.insert(0, str(_p))
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
import html, pathlib, re
P = pathlib.Path(__file__).parent
text = (P / 'PAPER.md').read_text()
styles = {'t': ParagraphStyle('t', fontName='Helvetica-Bold', fontSize=16, leading=20, alignment=TA_CENTER),
          's': ParagraphStyle('s', fontName='Helvetica-Oblique', fontSize=11, leading=14, alignment=TA_CENTER),
          'h': ParagraphStyle('h', fontName='Helvetica-Bold', fontSize=12, leading=15, spaceBefore=12),
          'b': ParagraphStyle('b', fontName='Times-Roman', fontSize=10.5, leading=14, spaceAfter=6)}
def story():
    out = []
    for i, line in enumerate(text.splitlines()):
        line = line.strip()
        if not line: continue
        if line.startswith('# '): out.append(Paragraph(html.escape(line[2:]), styles['t']))
        elif line.startswith('## '): out.append(Paragraph(html.escape(line[3:]), styles['s'] if i < 3 else styles['h']))
        else: out.append(Paragraph(html.escape(line.replace('*', '')), styles['b']))
    return out
def build(total):
    def footer(c, d):
        c.saveState(); c.setFont('Helvetica-Bold', 9)
        c.drawCentredString(LETTER[0] / 2, 0.55 * inch,
                            f"Mission 026: The General Reconstruction Dichotomy — Page {d.page} of {total}")
        c.restoreState()
    SimpleDocTemplate(str(P / 'PAPER.pdf'), pagesize=LETTER, topMargin=0.7 * inch,
                      bottomMargin=0.8 * inch, leftMargin=0.85 * inch,
                      rightMargin=0.85 * inch).build(story(), onFirstPage=footer, onLaterPages=footer)
def page_count():
    data = (P / 'PAPER.pdf').read_bytes()
    return len(re.findall(rb'/Type\s*/Page[^s]', data))
build(1)
total = page_count()
build(total)
assert page_count() == total
print(f'PAPER.pdf built, {total} pages stamped')
