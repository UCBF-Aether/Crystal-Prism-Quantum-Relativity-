#!/usr/bin/env python3
"""Render PAPER.md to PAPER.pdf with a stamped footer on every page.

Dependency: reportlab (pip install reportlab). Fonts: Liberation Serif
with DejaVu Sans fallback for math glyphs Liberation lacks.
Every page footer: 'The Triple-Intersection Architecture of E8 — Page N of M',
bold navy, bottom centre (same stamp style as Paper 11).
"""
import html
import re
from pathlib import Path

from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import (BaseDocTemplate, Frame, ListFlowable,
                                ListItem, PageTemplate, Paragraph, Spacer)

HERE = Path(__file__).resolve().parent
SRC = HERE / "PAPER.md"
OUT = HERE / "PAPER.pdf"
NAVY = "#0b2a5b"
STAMP = "The Triple-Intersection Architecture of E8 — Page {n} of {total}"

FONT_DIR = Path("/usr/share/fonts/truetype")
pdfmetrics.registerFont(TTFont(
    "Serif", str(FONT_DIR / "liberation/LiberationSerif-Regular.ttf")))
pdfmetrics.registerFont(TTFont(
    "Serif-Bold", str(FONT_DIR / "liberation/LiberationSerif-Bold.ttf")))
pdfmetrics.registerFont(TTFont(
    "Serif-Italic", str(FONT_DIR / "liberation/LiberationSerif-Italic.ttf")))
pdfmetrics.registerFont(TTFont(
    "Serif-BoldItalic",
    str(FONT_DIR / "liberation/LiberationSerif-BoldItalic.ttf")))
pdfmetrics.registerFont(TTFont(
    "Mono", str(FONT_DIR / "liberation/LiberationMono-Regular.ttf")))
pdfmetrics.registerFont(TTFont(
    "Symbols", str(FONT_DIR / "dejavu/DejaVuSans.ttf")))
pdfmetrics.registerFontFamily(
    "Serif", normal="Serif", bold="Serif-Bold",
    italic="Serif-Italic", boldItalic="Serif-BoldItalic")

# Glyphs present in the paper but missing from Liberation Serif.
FALLBACK = set("⁰⁺↦∈≅⊕⊥−×")


def inline(text):
    """Markdown inline subset -> ReportLab paragraph markup."""
    text = html.escape(text)
    text = re.sub(r"`([^`]+)`",
                  r'<font name="Mono" size="9">\1</font>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", text)
    for ch in FALLBACK:
        text = text.replace(ch, f'<font name="Symbols">{ch}</font>')
    return text


STYLES = {
    "title": ParagraphStyle(
        "title", fontName="Serif-Bold", fontSize=19, leading=24,
        alignment=TA_CENTER, textColor=NAVY, spaceAfter=10),
    "author": ParagraphStyle(
        "author", fontName="Serif", fontSize=12, leading=16,
        alignment=TA_CENTER, spaceAfter=14),
    "head": ParagraphStyle(
        "head", fontName="Serif-Bold", fontSize=13, leading=17,
        textColor=NAVY, spaceBefore=14, spaceAfter=6,
        keepWithNext=1),
    "body": ParagraphStyle(
        "body", fontName="Serif", fontSize=11, leading=15.5,
        alignment=TA_JUSTIFY, spaceAfter=7, splitLongWords=1),
    "small": ParagraphStyle(
        "small", fontName="Serif", fontSize=9.5, leading=13.5,
        alignment=TA_LEFT, spaceAfter=10, splitLongWords=1),
    "item": ParagraphStyle(
        "item", fontName="Serif", fontSize=11, leading=15.5,
        alignment=TA_LEFT, spaceAfter=4, splitLongWords=1),
}


def parse(md):
    """Split markdown into (kind, text) blocks, joining wrapped lines."""
    blocks, buf = [], []

    def flush():
        if buf:
            blocks.append((" ".join(buf)))
            buf.clear()

    for raw in md.splitlines():
        line = raw.rstrip()
        if not line.strip():
            flush()
        elif line.startswith("# "):
            flush(); blocks.append(("title", line[2:].strip()))
        elif line.startswith("## "):
            flush(); blocks.append(("head", line[3:].strip()))
        elif re.match(r"^(-|\d+\.)\s", line):
            flush(); buf.append(line.strip())
        elif line.startswith("  ") and buf:
            buf.append(line.strip())
        else:
            buf.append(line.strip())
    flush()
    # Re-tag plain joined blocks; list items keep their marker.
    out = []
    for b in blocks:
        if isinstance(b, tuple):
            out.append(b)
        elif re.match(r"^\d+\.\s", b):
            out.append(("numitem", b))
        elif re.match(r"^-\s", b):
            out.append(("item", b))
        else:
            out.append(("para", b))
    return out


class NumberedCanvas(canvas.Canvas):
    """Two-pass canvas so the stamp can say 'Page N of M'."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved = []

    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved)
        for state in self._saved:
            self.__dict__.update(state)
            self.setFont("Serif-Bold", 10.5)
            self.setFillColor(NAVY)
            self.drawCentredString(
                A4[0] / 2, 14 * mm,
                STAMP.format(n=self._pageNumber, total=total))
            super().showPage()
        super().save()


def main():
    blocks = parse(SRC.read_text())
    story, first_para = [], True
    items = []

    def flush_items():
        if items:
            numbered = items[0][0] == "numitem"
            story.append(ListFlowable(
                [ListItem(Paragraph(inline(t), STYLES["item"]),
                          leftIndent=14) for _, t in items],
                bulletType="1" if numbered else "bullet",
                start="1" if numbered else "•", leftIndent=14))
            items.clear()

    for kind, text in blocks:
        if kind in ("item", "numitem"):
            if items and items[0][0] != kind:
                flush_items()
            items.append((kind, re.sub(r"^(-|\d+\.)\s+", "", text)))
            continue
        flush_items()
        if kind == "title":
            story.append(Paragraph(inline(text), STYLES["title"]))
        elif kind == "head":
            story.append(Paragraph(inline(text), STYLES["head"]))
        elif first_para:
            story.append(Paragraph(inline(text), STYLES["author"]))
            first_para = False
        elif text.startswith("*Computational package:*"):
            story.append(Paragraph(inline(text), STYLES["small"]))
            story.append(Spacer(1, 4))
        else:
            story.append(Paragraph(inline(text), STYLES["body"]))
    flush_items()

    doc = BaseDocTemplate(
        str(OUT), pagesize=A4,
        leftMargin=22 * mm, rightMargin=22 * mm,
        topMargin=20 * mm, bottomMargin=22 * mm,
        title="The Triple-Intersection Architecture of E8: An Exact Census of A8, D8, and E6 Subsystems",
        author="Cory Brent")
    frame = Frame(doc.leftMargin, doc.bottomMargin,
                  doc.width, doc.height, id="main")
    doc.addPageTemplates([PageTemplate(id="page", frames=[frame])])
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"wrote {OUT.name} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
