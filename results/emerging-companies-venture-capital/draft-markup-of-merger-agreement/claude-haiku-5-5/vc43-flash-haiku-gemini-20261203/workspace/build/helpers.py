from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def base_doc(landscape=False, body_size=10):
    doc = Document()
    st = doc.styles['Normal']
    st.font.name = 'Calibri'
    st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
    st.font.size = Pt(body_size)
    st.paragraph_format.space_after = Pt(4)
    st.paragraph_format.line_spacing = 1.08
    for name, size in [('Heading 1', 12.5), ('Heading 2', 11), ('Heading 3', 10)]:
        h = doc.styles[name]
        h.font.name = 'Calibri'
        h.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
        h.font.size = Pt(size)
        h.font.bold = True
        h.font.color.rgb = RGBColor(0x1F, 0x2A, 0x44)
        h.paragraph_format.space_before = Pt(10 if name == 'Heading 1' else 7)
        h.paragraph_format.space_after = Pt(3)
        h.paragraph_format.keep_with_next = True
    sec = doc.sections[0]
    if landscape:
        sec.orientation = WD_ORIENT.LANDSCAPE
        sec.page_width, sec.page_height = Inches(11), Inches(8.5)
        sec.left_margin = sec.right_margin = Inches(0.5)
        sec.top_margin = sec.bottom_margin = Inches(0.6)
    else:
        sec.page_width, sec.page_height = Inches(8.5), Inches(11)
        sec.left_margin = sec.right_margin = Inches(1)
        sec.top_margin = sec.bottom_margin = Inches(0.9)
    return doc

def add_page_field(paragraph):
    run = paragraph.add_run()
    for tag, text in [('begin', None), (None, 'PAGE'), ('end', None)]:
        if tag:
            el = OxmlElement('w:fldChar'); el.set(qn('w:fldCharType'), tag)
        else:
            el = OxmlElement('w:instrText'); el.set(qn('xml:space'), 'preserve'); el.text = text
        run._r.append(el)
    run.font.size = Pt(8)

def header_footer(doc, header_text, footer_text):
    for sec in doc.sections:
        hp = sec.header.paragraphs[0]
        hp.text = ''
        r = hp.add_run(header_text); r.font.size = Pt(7.5); r.bold = True
        r.font.color.rgb = RGBColor(0x80, 0x1F, 0x1F)
        hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fp = sec.footer.paragraphs[0]
        fp.text = ''
        r = fp.add_run(footer_text + '   |   Page '); r.font.size = Pt(8)
        add_page_field(fp)
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER

def para(doc, text, bold=False, italic=False, size=None, align=None, space_after=None, indent=None, color=None):
    p = doc.add_paragraph()
    _runs(p, text, bold, italic, size, color)
    if align == 'center': p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if align == 'justify': p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    if indent: p.paragraph_format.left_indent = Inches(indent)
    return p

def _runs(p, text, bold=False, italic=False, size=None, color=None):
    # supports **bold** segments inline
    parts = text.split('**')
    for i, seg in enumerate(parts):
        if not seg: continue
        r = p.add_run(seg)
        r.bold = bold or (i % 2 == 1)
        r.italic = italic
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = RGBColor(*color)

def bullet(doc, text, level=0, size=None):
    p = doc.add_paragraph(style='List Bullet' if level == 0 else 'List Bullet 2')
    _runs(p, text, size=size)
    p.paragraph_format.space_after = Pt(2)
    return p

def rider(doc, title, paragraphs):
    t = doc.add_table(rows=1, cols=1)
    t.style = 'Table Grid'
    c = t.rows[0].cells[0]
    shade(c, 'F2F2F2')
    c.paragraphs[0].text = ''
    _runs(c.paragraphs[0], title, bold=True, size=9)
    for ptxt in paragraphs:
        p = c.add_paragraph()
        _runs(p, ptxt, size=9)
        p.paragraph_format.space_after = Pt(3)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement('w:tblHeader'); el.set(qn('w:val'), 'true'); trPr.append(el)

def no_split(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement('w:cantSplit'); el.set(qn('w:val'), 'true'); trPr.append(el)

def table(doc, headers, rows, widths, size=8, header_fill='1F2A44', pri_col=None, zebra=False):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    hdr = t.rows[0]
    repeat_header(hdr)
    for i, h in enumerate(headers):
        c = hdr.cells[i]
        c.width = Inches(widths[i])
        c.paragraphs[0].text = ''
        r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        shade(c, header_fill)
    pri_colors = {'C': 'F4CCCC', 'H': 'FCE5CD', 'M': 'FFF2CC', 'L': 'D9EAD3', 'N': 'D9E2F3'}
    for ri, row in enumerate(rows):
        rc = t.add_row()
        for i, val in enumerate(row):
            c = rc.cells[i]
            c.width = Inches(widths[i])
            lines = str(val).split('\n')
            c.paragraphs[0].text = ''
            for li, line in enumerate(lines):
                p = c.paragraphs[0] if li == 0 else c.add_paragraph()
                p.paragraph_format.space_after = Pt(1)
                p.paragraph_format.line_spacing = 1.0
                _runs(p, line, size=size)
            if pri_col is not None and i == pri_col and str(val)[:1] in pri_colors:
                shade(c, pri_colors[str(val)[:1]])
            elif zebra and ri % 2 == 1:
                shade(c, 'F7F7F7')
    set_col_widths(t, widths)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def set_col_widths(t, widths):
    tbl = t._tbl
    grid = tbl.tblGrid
    for gc in list(grid):
        grid.remove(gc)
    for w in widths:
        gc = OxmlElement('w:gridCol'); gc.set(qn('w:w'), str(int(w*1440))); grid.append(gc)
    tblPr = tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    for row in t.rows:
        for i, c in enumerate(row.cells):
            if i < len(widths): c.width = Inches(widths[i])
