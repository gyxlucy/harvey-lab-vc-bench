import re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

TOKEN = re.compile(r'(\*\*.+?\*\*|\[\[.+?\]\]|__.+?__)')

def new_doc(font='Times New Roman', size=11):
    d = Document()
    for s in d.sections:
        s.left_margin = s.right_margin = Inches(1)
        s.top_margin = s.bottom_margin = Inches(0.9)
    st = d.styles['Normal']
    st.font.name = font
    st.font.size = Pt(size)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), font)
    st.paragraph_format.space_after = Pt(6)
    st.paragraph_format.line_spacing = 1.08
    return d

def add_runs(p, text, size=None, color=None):
    for part in TOKEN.split(text):
        if not part:
            continue
        if part.startswith('**') and part.endswith('**'):
            r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith('[[') and part.endswith(']]'):
            r = p.add_run('[' + part[2:-2] + ']')
            r.bold = True; r.italic = True
            r.font.highlight_color = WD_COLOR_INDEX.YELLOW
        elif part.startswith('__') and part.endswith('__'):
            r = p.add_run(part[2:-2]); r.italic = True
        else:
            r = p.add_run(part)
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = RGBColor(*color)
    return p

def para(d, text, align=None, indent=0, first=None, size=None, after=6, before=0, keep=False):
    p = d.add_paragraph()
    add_runs(p, text, size=size)
    pf = p.paragraph_format
    pf.space_after = Pt(after); pf.space_before = Pt(before)
    if indent: pf.left_indent = Inches(indent)
    if first is not None: pf.first_line_indent = Inches(first)
    if keep: pf.keep_with_next = True
    if align == 'c': p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == 'j': p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    elif align == 'r': p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    return p

def heading(d, text, size=11, before=10, after=4, align=None, caps=False):
    p = d.add_paragraph()
    r = p.add_run(text.upper() if caps else text)
    r.bold = True; r.font.size = Pt(size)
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.keep_with_next = True
    if align == 'c': p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return p

def bullet(d, text, level=0, size=None):
    p = d.add_paragraph(style='List Bullet')
    add_runs(p, text, size=size)
    p.paragraph_format.left_indent = Inches(0.35 + 0.3*level)
    p.paragraph_format.space_after = Pt(3)
    return p

def shade(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)

def set_repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement('w:tblHeader'); el.set(qn('w:val'), 'true'); trPr.append(el)

def table(d, headers, rows, widths, size=8.5, header_fill='D9D9D9', fills=None):
    t = d.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    hdr = t.rows[0]
    set_repeat_header(hdr)
    for i, h in enumerate(headers):
        c = hdr.cells[i]; c.width = Inches(widths[i])
        c.text = ''
        p = c.paragraphs[0]; r = p.add_run(h); r.bold = True; r.font.size = Pt(size)
        p.paragraph_format.space_after = Pt(0)
        shade(c, header_fill)
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for i, val in enumerate(row):
            c = cells[i]; c.width = Inches(widths[i]); c.text = ''
            lines = val.split('\n') if isinstance(val, str) else [str(val)]
            for li, line in enumerate(lines):
                p = c.paragraphs[0] if li == 0 else c.add_paragraph()
                add_runs(p, line, size=size)
                p.paragraph_format.space_after = Pt(1)
                p.paragraph_format.line_spacing = 1.0
            if fills and fills.get((ri, i)):
                shade(c, fills[(ri, i)])
    fix_widths(t, widths)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def fix_widths(t, widths):
    tbl = t._tbl
    tblPr = tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    grid = tbl.find(qn('w:tblGrid'))
    if grid is not None:
        for gc, w in zip(grid.findall(qn('w:gridCol')), widths):
            gc.set(qn('w:w'), str(int(w * 1440)))
    for row in t.rows:
        for c, w in zip(row.cells, widths):
            c.width = Inches(w)

def page_number_footer(d, left_text=''):
    for s in d.sections:
        f = s.footer
        p = f.paragraphs[0]
        p.text = ''
        r = p.add_run(left_text + ('    ' if left_text else '') + 'Page ')
        r.font.size = Pt(8)
        for code in ['PAGE']:
            fld_begin = OxmlElement('w:fldChar'); fld_begin.set(qn('w:fldCharType'), 'begin')
            instr = OxmlElement('w:instrText'); instr.set(qn('xml:space'), 'preserve'); instr.text = code
            fld_end = OxmlElement('w:fldChar'); fld_end.set(qn('w:fldCharType'), 'end')
            run = p.add_run(); run.font.size = Pt(8)
            run._r.append(fld_begin); run._r.append(instr); run._r.append(fld_end)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER

def header_text(d, text):
    for s in d.sections:
        h = s.header
        p = h.paragraphs[0]
        p.text = ''
        r = p.add_run(text); r.font.size = Pt(8); r.italic = True
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
