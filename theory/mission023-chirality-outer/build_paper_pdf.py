#!/usr/bin/env python3
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
import html, pathlib
P=pathlib.Path(__file__).parent
text=(P/'PAPER.md').read_text()
styles={'t':ParagraphStyle('t',fontName='Helvetica-Bold',fontSize=16,leading=20,alignment=TA_CENTER),
's':ParagraphStyle('s',fontName='Helvetica-Oblique',fontSize=11,leading=14,alignment=TA_CENTER),
'h':ParagraphStyle('h',fontName='Helvetica-Bold',fontSize=12,leading=15,spaceBefore=12),
'b':ParagraphStyle('b',fontName='Times-Roman',fontSize=10.5,leading=14,spaceAfter=6)}
story=[]
for i,line in enumerate(text.splitlines()):
    line=line.strip()
    if not line: continue
    if line.startswith('# '): story.append(Paragraph(html.escape(line[2:]),styles['t']))
    elif line.startswith('## '): story.append(Paragraph(html.escape(line[3:]),styles['s'] if i<3 else styles['h']))
    else: story.append(Paragraph(html.escape(line.replace('*','')),styles['b']))
def footer(c,d):
    c.saveState(); c.setFont('Helvetica-Bold',9)
    c.drawCentredString(LETTER[0]/2,0.55*inch,f"Mission 023: Chirality and Outer Automorphisms — Page {d.page} of 3")
    c.restoreState()
SimpleDocTemplate(str(P/'PAPER.pdf'),pagesize=LETTER,topMargin=0.7*inch,bottomMargin=0.8*inch,leftMargin=0.85*inch,rightMargin=0.85*inch).build(story,onFirstPage=footer,onLaterPages=footer)
print('PAPER.pdf built')
