from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def new_doc(font="Times New Roman", size=11):
    d = Document()
    for s in d.sections:
        s.left_margin = s.right_margin = Inches(1)
        s.top_margin = s.bottom_margin = Inches(1)
    st = d.styles["Normal"]
    st.font.name = font
    st.font.size = Pt(size)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), font)
    st.paragraph_format.space_after = Pt(6)
    for name, sz in [("Heading 1", 12), ("Heading 2", 11), ("Heading 3", 11)]:
        h = d.styles[name]
        h.font.name = font
        h.font.size = Pt(sz)
        h.font.bold = True
        h.font.color.rgb = RGBColor(0, 0, 0)
        h.element.rPr.rFonts.set(qn("w:eastAsia"), font)
        h.paragraph_format.space_before = Pt(10)
        h.paragraph_format.space_after = Pt(4)
        h.paragraph_format.keep_with_next = True
    return d

def _field(run, instr):
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = instr
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "separate")
    t = OxmlElement("w:t"); t.text = "1"
    f3 = OxmlElement("w:fldChar"); f3.set(qn("w:fldCharType"), "end")
    for el in (f1, it, f2, t, f3):
        run._r.append(el)

def header_footer(d, header_text, footer_text):
    for s in d.sections:
        hp = s.header.paragraphs[0]
        hp.text = ""
        r = hp.add_run(header_text); r.font.size = Pt(8); r.bold = True
        hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fp = s.footer.paragraphs[0]
        fp.text = ""
        r = fp.add_run(footer_text + "   |   Page "); r.font.size = Pt(8)
        r2 = fp.add_run(); r2.font.size = Pt(8); _field(r2, "PAGE")
        r3 = fp.add_run(" of "); r3.font.size = Pt(8)
        r4 = fp.add_run(); r4.font.size = Pt(8); _field(r4, "NUMPAGES")
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER

def para(d, text="", bold=False, italic=False, align=None, size=None, space_after=None, indent=None, keep=False):
    p = d.add_paragraph()
    _runs(p, text, bold, italic, size)
    if align == "center": p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == "justify": p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    elif align == "right": p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    if indent is not None: p.paragraph_format.left_indent = Inches(indent)
    if keep: p.paragraph_format.keep_with_next = True
    return p

def _runs(p, text, bold=False, italic=False, size=None):
    # supports **bold** segments inline
    parts = text.split("**")
    for i, seg in enumerate(parts):
        if not seg: continue
        r = p.add_run(seg)
        r.bold = bold or (i % 2 == 1)
        r.italic = italic
        if size: r.font.size = Pt(size)

def bullet(d, text, level=0, size=None):
    p = d.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent = Inches(0.3 + 0.25*level)
    p.paragraph_format.space_after = Pt(3)
    _runs(p, text, size=size)
    return p

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)

def table(d, headers, rows, widths, size=8.5, header_fill="D9D9D9"):
    t = d.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    hdr = t.rows[0]
    trPr = hdr._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
    for i, h in enumerate(headers):
        c = hdr.cells[i]
        c.width = Inches(widths[i])
        c.text = ""
        p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h); r.bold = True; r.font.size = Pt(size)
        shade(c, header_fill)
    for row in rows:
        rc = t.add_row().cells
        for i, val in enumerate(row):
            rc[i].width = Inches(widths[i])
            rc[i].text = ""
            lines = str(val).split("\n")
            for j, line in enumerate(lines):
                p = rc[i].paragraphs[0] if j == 0 else rc[i].add_paragraph()
                p.paragraph_format.space_after = Pt(1)
                _runs(p, line, size=size)
    fix_widths(t, widths)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def fix_widths(t, widths):
    tbl = t._tbl
    tblPr = tbl.tblPr
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
    for i, w in enumerate(widths):
        t.columns[i].width = Inches(w)
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Inches(w)
