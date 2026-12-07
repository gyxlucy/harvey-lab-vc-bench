from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def new_doc():
    d = Document()
    st = d.styles['Normal']
    st.font.name = 'Times New Roman'
    st.font.size = Pt(11)
    rpr = st.element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'):
        rf.set(qn(a), 'Times New Roman')
    pf = st.paragraph_format
    pf.space_after = Pt(10)
    pf.line_spacing = 1.15
    for s in d.sections:
        s.left_margin = Inches(1.0); s.right_margin = Inches(1.0)
        s.top_margin = Inches(1.0); s.bottom_margin = Inches(1.0)
    return d

def _runs(p, text, bold=False, italic=False, underline=False, size=None, color=None):
    """Parse **bold** and __underline__ markers into runs."""
    import re
    # tokenize on ** and __
    tokens = re.split(r'(\*\*|__)', text)
    b = bold; u = underline
    for t in tokens:
        if t == '**':
            b = not b; continue
        if t == '__':
            u = not u; continue
        if t == '':
            continue
        r = p.add_run(t)
        r.bold = b; r.italic = italic; r.underline = u
        if size: r.font.size = size
        if color: r.font.color.rgb = color
    return p

def para(d, text='', align=None, bold=False, italic=False, size=None,
         space_before=None, space_after=None, indent=None, first_line=None,
         keep_with_next=False, style=None):
    p = d.add_paragraph(style=style)
    if text:
        _runs(p, text, bold=bold, italic=italic, size=size)
    if align is not None: p.alignment = align
    pf = p.paragraph_format
    if space_before is not None: pf.space_before = space_before
    if space_after is not None: pf.space_after = space_after
    if indent is not None: pf.left_indent = indent
    if first_line is not None: pf.first_line_indent = first_line
    if keep_with_next: pf.keep_with_next = True
    return p

def center(d, text, bold=False, size=None, space_after=None, space_before=None):
    return para(d, text, align=WD_ALIGN_PARAGRAPH.CENTER, bold=bold, size=size,
                space_after=space_after, space_before=space_before)

def h1(d, text):
    p = d.add_paragraph()
    _runs(p, text, bold=True)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.keep_with_next = True
    return p

def h2(d, text):
    p = d.add_paragraph()
    _runs(p, text, bold=True)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    return p

def h3(d, text):
    p = d.add_paragraph()
    _runs(p, text, bold=True, italic=False)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    return p

def body(d, text, indent=Inches(0.0), first_line=None, space_after=Pt(10)):
    return para(d, text, indent=indent, first_line=first_line, space_after=space_after,
                align=WD_ALIGN_PARAGRAPH.JUSTIFY)

def sub(d, label, text, level=1):
    """Indented sub-clause like (a) ..."""
    ind = Inches(0.5 * level)
    p = d.add_paragraph()
    _runs(p, label + ' ' + text)
    p.paragraph_format.left_indent = ind
    p.paragraph_format.space_after = Pt(8)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return p

def page_break(d):
    d.add_page_break()

def set_cell(cell, text, bold=False, align=None, size=None):
    cell.text = ''
    p = cell.paragraphs[0]
    _runs(p, text, bold=bold, size=size)
    if align is not None: p.alignment = align
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.space_before = Pt(2)
    return cell

def shade(cell, fill='D9D9D9'):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), fill)
    tcPr.append(sh)

def add_footer(d, text):
    for s in d.sections:
        f = s.footer
        p = f.paragraphs[0]
        p.text = ''
        r = p.add_run(text)
        r.font.size = Pt(9)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
