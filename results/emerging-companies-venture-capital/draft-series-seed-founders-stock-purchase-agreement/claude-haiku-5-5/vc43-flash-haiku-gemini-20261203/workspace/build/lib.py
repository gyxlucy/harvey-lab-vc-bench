import re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

TOKEN = re.compile(r'(\*\*.+?\*\*|\*[^*]+?\*)')

def new_doc(header_text, font="Times New Roman", size=11):
    d = Document()
    st = d.styles["Normal"]
    st.font.name = font
    st.font.size = Pt(size)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), font)
    pf = st.paragraph_format
    pf.space_after = Pt(6)
    pf.line_spacing = 1.08
    for s in d.sections:
        s.left_margin = s.right_margin = Inches(1)
        s.top_margin = s.bottom_margin = Inches(1)
        hp = s.header.paragraphs[0]
        hp.text = ""
        r = hp.add_run(header_text)
        r.font.size = Pt(8); r.italic = True
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        fp = s.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        _field(fp, "PAGE")
    return d

def _field(par, code):
    r = par.add_run()
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = code
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "separate")
    t = OxmlElement("w:t"); t.text = "1"
    f3 = OxmlElement("w:fldChar"); f3.set(qn("w:fldCharType"), "end")
    for el in (f1, it, f2, t, f3):
        r._r.append(el)
    r.font.size = Pt(9)

def runs(par, text, size=None, bold_all=False, italic_all=False, color=None):
    for piece in TOKEN.split(text):
        if not piece:
            continue
        b = bold_all; i = italic_all
        if piece.startswith("**") and piece.endswith("**"):
            piece = piece[2:-2]; b = True
        elif piece.startswith("*") and piece.endswith("*") and len(piece) > 2:
            piece = piece[1:-1]; i = True
        r = par.add_run(piece)
        r.bold = b; r.italic = i
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = RGBColor(*color)
    return par

def title(d, text, size=14, space_after=6):
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    runs(p, text, size=size, bold_all=True)
    p.paragraph_format.space_after = Pt(space_after)
    return p

def center(d, text, size=11, bold=False, italic=False):
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    runs(p, text, size=size, bold_all=bold, italic_all=italic)
    return p

def heading(d, text, size=11):
    p = d.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.keep_with_next = True
    runs(p, text, size=size, bold_all=True)
    return p

def para(d, text, indent=0.0, first=0.0, justify=True, size=None, italic=False, space_after=None):
    p = d.add_paragraph()
    if justify: p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Inches(indent)
    p.paragraph_format.first_line_indent = Inches(first)
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    runs(p, text, size=size, italic_all=italic)
    return p

def bullet(d, text, level=0, size=None):
    p = d.add_paragraph(style="List Bullet" if level == 0 else "List Bullet 2")
    p.paragraph_format.space_after = Pt(3)
    runs(p, text, size=size)
    return p

def page_break(d):
    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

def _shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)

def table(d, rows, widths=None, header=True, size=9):
    t = d.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    if widths:
        t.autofit = False
        for ci, w in enumerate(widths):
            t.columns[ci].width = Inches(w)
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            c = t.cell(ri, ci)
            c.text = ""
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(1)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            lines = str(val).split("\n")
            for li, line in enumerate(lines):
                if li > 0:
                    p = c.add_paragraph(); p.paragraph_format.space_after = Pt(1)
                runs(p, line, size=size, bold_all=(header and ri == 0))
            if header and ri == 0:
                _shade(c, "D9D9D9")
            if widths:
                c.width = Inches(widths[ci])
    if header:
        trPr = t.rows[0]._tr.get_or_add_trPr()
        th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def boxed_note(d, lines, fill="FFF2CC", size=9):
    t = d.add_table(rows=1, cols=1); t.style = "Table Grid"
    c = t.cell(0, 0); _shade(c, fill); c.text = ""
    first = True
    for line in lines:
        p = c.paragraphs[0] if first else c.add_paragraph()
        first = False
        p.paragraph_format.space_after = Pt(2)
        runs(p, line, size=size)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
