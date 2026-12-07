from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x1F, 0x38, 0x64)
doc = Document()

# ---------- base styles ----------
st = doc.styles['Normal']
st.font.name = 'Calibri'; st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
st.paragraph_format.space_after = Pt(5)
st.paragraph_format.line_spacing = 1.08
for name, size in [('Heading 1', 14), ('Heading 2', 11.5), ('Heading 3', 10.5)]:
    h = doc.styles[name]
    h.font.name = 'Calibri'; h.font.size = Pt(size); h.font.bold = True
    h.font.color.rgb = NAVY
    h.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
    h.paragraph_format.space_before = Pt(12 if name == 'Heading 1' else 9)
    h.paragraph_format.space_after = Pt(4)
    h.paragraph_format.keep_with_next = True
lb = doc.styles['List Bullet']; lb.font.size = Pt(10)
lb.paragraph_format.space_after = Pt(3)

sec = doc.sections[0]
sec.page_width = Inches(8.5); sec.page_height = Inches(11)
for m in ('left_margin', 'right_margin'):
    setattr(sec, m, Inches(0.6))
sec.top_margin = Inches(0.6); sec.bottom_margin = Inches(0.6)

def add_field(par, instr):
    r = par.add_run()
    f1 = OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'), 'begin')
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = instr
    f2 = OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'), 'end')
    r._r.append(f1); r._r.append(it); r._r.append(f2)
    r.font.size = Pt(8)

hp = sec.header.paragraphs[0]
hp.text = 'PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT — DRAFT FOR PARTNER REVIEW'
hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
for r in hp.runs: r.font.size = Pt(8); r.font.color.rgb = RGBColor(0x80, 0x80, 0x80)
fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run('Ridgeline Biosciences — Bridge Note Term Extraction  |  Page '); r.font.size = Pt(8)
add_field(fp, 'PAGE')

# ---------- helpers ----------
def P(text='', bold=False, italic=False, size=None, align=None, after=None, color=None):
    p = doc.add_paragraph()
    _runs(p, text, bold, italic, size, color)
    if align: p.alignment = align
    if after is not None: p.paragraph_format.space_after = Pt(after)
    return p

def _runs(p, text, bold=False, italic=False, size=None, color=None):
    # supports **bold** segments
    parts = text.split('**')
    for i, seg in enumerate(parts):
        if not seg: continue
        r = p.add_run(seg)
        r.bold = bold or (i % 2 == 1)
        r.italic = italic
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = color

def B(text, level=0):
    p = doc.add_paragraph(style='List Bullet')
    if level: p.paragraph_format.left_indent = Inches(0.25 + 0.25 * level)
    _runs(p, text)
    return p

_num = [0]
def N(text):
    _num[0] += 1
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.3)
    p.paragraph_format.first_line_indent = Inches(-0.3)
    p.paragraph_format.space_after = Pt(3)
    _runs(p, f"{_num[0]}.\t" + text)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(0.3))
    return p

def H1(t):
    _num[0] = 0; doc.add_heading(t, level=1)
def H2(t):
    _num[0] = 0; doc.add_heading(t, level=2)
def H3(t):
    _num[0] = 0; doc.add_heading(t, level=3)

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)

def cell_margins(table, top=30, bottom=30, left=60, right=60):
    tblPr = table._tbl.tblPr
    mar = OxmlElement('w:tblCellMar')
    for k, v in (('top', top), ('left', left), ('bottom', bottom), ('right', right)):
        e = OxmlElement(f'w:{k}'); e.set(qn('w:w'), str(v)); e.set(qn('w:type'), 'dxa'); mar.append(e)
    tblPr.append(mar)

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    e = OxmlElement('w:tblHeader'); e.set(qn('w:val'), 'true'); trPr.append(e)

def T(headers, rows, widths, size=8, first_col_bold=True, zebra=True, align_right_cols=()):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = doc.styles['Table Grid']
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    cell_margins(t)
    hdr = t.rows[0]
    repeat_header(hdr)
    for i, h in enumerate(headers):
        c = hdr.cells[i]; c.width = Inches(widths[i])
        c.paragraphs[0].paragraph_format.space_after = Pt(0)
        _runs(c.paragraphs[0], h, bold=True, size=size, color=RGBColor(0xFF, 0xFF, 0xFF))
        shade(c, '1F3864')
    for ri, row in enumerate(rows):
        rc = t.add_row().cells
        for i, val in enumerate(row):
            c = rc[i]; c.width = Inches(widths[i])
            lines = str(val).split('\n')
            for li, line in enumerate(lines):
                para = c.paragraphs[0] if li == 0 else c.add_paragraph()
                para.paragraph_format.space_after = Pt(0)
                para.paragraph_format.line_spacing = 1.0
                if i in align_right_cols: para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                _runs(para, line, bold=(first_col_bold and i == 0), size=size)
            if zebra and ri % 2 == 1: shade(c, 'F2F5FA')
    # set grid widths too
    grid = t._tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn('w:gridCol'))):
        gc.set(qn('w:w'), str(int(widths[i] * 1440)))
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def BOX(lines, fill='EAF1FB'):
    t = doc.add_table(rows=1, cols=1); t.style = doc.styles['Table Grid']; t.autofit = False
    cell_margins(t, 80, 80, 120, 120)
    c = t.rows[0].cells[0]; c.width = Inches(7.3); shade(c, fill)
    for i, line in enumerate(lines):
        para = c.paragraphs[0] if i == 0 else c.add_paragraph()
        para.paragraph_format.space_after = Pt(3)
        _runs(para, line, size=9.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

exec(open('work/content.py').read())

doc.save('output/convertible-note-term-extraction.docx')
print('saved')
