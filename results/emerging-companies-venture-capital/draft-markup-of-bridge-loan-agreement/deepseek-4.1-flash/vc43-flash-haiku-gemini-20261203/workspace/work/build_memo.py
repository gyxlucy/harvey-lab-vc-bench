# -*- coding: utf-8 -*-
"""Build the summary memo as a .docx with tight, professional styling."""
import re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Page setup: 0.8" margins
for s in doc.sections:
    s.top_margin = Inches(0.7); s.bottom_margin = Inches(0.7)
    s.left_margin = Inches(0.8); s.right_margin = Inches(0.8)

# Base style
st = doc.styles["Normal"]
st.font.name = "Times New Roman"
st.font.size = Pt(9.5)
st.paragraph_format.space_after = Pt(3)
st.paragraph_format.space_before = Pt(0)
st.paragraph_format.line_spacing = 1.0

def add_para(text, bold=False, italic=False, size=9.5, align=None, space_after=3, space_before=0):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    if align: p.alignment = align
    # parse **bold** and *italic* inline
    parts = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text)
    for part in parts:
        if not part: continue
        if part.startswith("**") and part.endswith("**"):
            r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith("*") and part.endswith("*"):
            r = p.add_run(part[1:-1]); r.italic = True
        else:
            r = p.add_run(part)
        r.font.size = Pt(size)
        r.font.name = "Times New Roman"
    return p

# Header
add_para("PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT", bold=True, size=9, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_para("MEMORANDUM", bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)

# Header table
tbl = doc.add_table(rows=5, cols=2)
tbl.autofit = False
rows = [
    ("TO:", "Sarah Goldstein, Partner"),
    ("FROM:", "Marcus Chen, Associate"),
    ("DATE:", "March 5, 2025"),
    ("RE:", "Meridian Biosciences, Inc. — Bridge Loan Agreement (Cascadia Ventures Fund III, LP); Summary of Markup"),
    ("MATTER:", "Meridian Biosciences — Bridge Financing (2025)"),
]
for i,(a,b) in enumerate(rows):
    c0 = tbl.cell(i,0); c1 = tbl.cell(i,1)
    c0.width = Inches(0.9); c1.width = Inches(5.9)
    p0 = c0.paragraphs[0]; p0.paragraph_format.space_after = Pt(1)
    r0 = p0.add_run(a); r0.bold = True; r0.font.size = Pt(10); r0.font.name="Times New Roman"
    p1 = c1.paragraphs[0]; p1.paragraph_format.space_after = Pt(1)
    r1 = p1.add_run(b); r1.font.size = Pt(10); r1.font.name="Times New Roman"

add_para("", space_after=2)

# Body content
BODY = open("work/memo_body.md", encoding="utf-8").read()
for line in BODY.split("\n"):
    line = line.rstrip()
    if not line.strip():
        continue
    if line.strip() == "---":
        from docx.oxml.ns import qn
        from docx.oxml import OxmlElement
        sep = doc.add_paragraph()
        sep.paragraph_format.space_after = Pt(2)
        sep.paragraph_format.space_before = Pt(1)
        pPr = sep._p.get_or_add_pPr()
        pbdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        bottom.set(qn("w:val"), "single"); bottom.set(qn("w:sz"), "6")
        bottom.set(qn("w:space"), "1"); bottom.set(qn("w:color"), "808080")
        pbdr.append(bottom); pPr.append(pbdr)
        continue
    if line.startswith("**") and line.endswith("**") and line.count("**")==2 and len(line)<80:
        # section heading
        add_para(line, size=10.5, space_before=5, space_after=2)
        continue
    add_para(line, size=9.5, space_after=1)

doc.save("output/markup-summary-memo.docx")
print("memo built")
