import re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_COLOR_INDEX, WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

TOKEN = re.compile(r'(\*\*.+?\*\*|\[\[.+?\]\])')

def new_doc():
    d = Document()
    for s in d.sections:
        s.left_margin = s.right_margin = Inches(1)
        s.top_margin = s.bottom_margin = Inches(1)
    st = d.styles['Normal']
    st.font.name = 'Times New Roman'
    st.font.size = Pt(11)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    st.paragraph_format.space_after = Pt(6)
    return d

def runs(p, text, size=None, italic=False):
    for part in TOKEN.split(text):
        if not part:
            continue
        if part.startswith('**') and part.endswith('**'):
            r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith('[[') and part.endswith(']]'):
            r = p.add_run('[' + part[2:-2] + ']')
            r.font.highlight_color = WD_COLOR_INDEX.YELLOW
        else:
            r = p.add_run(part)
        if size: r.font.size = Pt(size)
        if italic: r.italic = True
    return p

def para(d, text, align=None, size=None, italic=False, space_after=None, indent=None):
    p = d.add_paragraph()
    runs(p, text, size=size, italic=italic)
    if align == 'c': p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if align == 'j': p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    if indent: p.paragraph_format.left_indent = Inches(indent)
    return p

def bullet(d, text, level=0):
    p = d.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.35 + 0.3*level)
    p.paragraph_format.space_after = Pt(3)
    runs(p, text)
    return p

def heading(d, text, size=12, align=None):
    p = d.add_paragraph()
    r = p.add_run(text); r.bold = True; r.font.size = Pt(size)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    if align == 'c': p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return p

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)

def table(d, header, rows, widths, size=9.5, header_fill='D9D9D9'):
    ncols = len(widths)
    t = d.add_table(rows=1 if header else 0, cols=ncols)
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, h in enumerate(header or []):
        c = t.rows[0].cells[i]
        c.text = ''
        p = c.paragraphs[0]
        r = p.add_run(h); r.bold = True; r.font.size = Pt(size)
        shade(c, header_fill)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ''
            lines = val.split('\n')
            for j, line in enumerate(lines):
                p = cells[i].paragraphs[0] if j == 0 else cells[i].add_paragraph()
                p.paragraph_format.space_after = Pt(1)
                runs(p, line, size=size)
    for i, w in enumerate(widths):
        t.columns[i].width = Inches(w)
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Inches(w)
    if header:
        trPr = t.rows[0]._tr.get_or_add_trPr()
        th = OxmlElement('w:tblHeader'); th.set(qn('w:val'), 'true'); trPr.append(th)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def footer_text(d, text):
    for s in d.sections:
        p = s.footer.paragraphs[0]
        p.text = ''
        r = p.add_run(text); r.font.size = Pt(8); r.italic = True
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
