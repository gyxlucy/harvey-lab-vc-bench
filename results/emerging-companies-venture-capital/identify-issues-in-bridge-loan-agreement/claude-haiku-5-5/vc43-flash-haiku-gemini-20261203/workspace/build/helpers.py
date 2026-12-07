from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x1F, 0x3A, 0x5F)
TIER_FILL = {
    'T1': 'C00000', 'T2': 'E36C09', 'T3': 'BF9000', 'T4': '7F7F7F',
}
TIER_TEXT = {'T1': 'Tier 1 - Critical (closing blocker)', 'T2': 'Tier 2 - High (fix before signing)',
             'T3': 'Tier 3 - Medium (negotiate)', 'T4': 'Tier 4 - Clean-up'}

def shade(cell, hex_fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hex_fill)
    tcPr.append(shd)

def set_cell_margins(table, top=40, start=60, bottom=40, end=60):
    tblPr = table._tbl.tblPr
    mar = OxmlElement('w:tblCellMar')
    for k, v in (('top', top), ('start', start), ('bottom', bottom), ('end', end)):
        el = OxmlElement(f'w:{k}'); el.set(qn('w:w'), str(v)); el.set(qn('w:type'), 'dxa'); mar.append(el)
    tblPr.append(mar)

def fix_grid(t, widths):
    tblPr = t._tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    tw = OxmlElement('w:tblW'); tw.set(qn('w:w'), str(int(sum(widths)*1440))); tw.set(qn('w:type'), 'dxa')
    for old in tblPr.findall(qn('w:tblW')):
        tblPr.remove(old)
    tblPr.append(tw)
    for i, w in enumerate(widths):
        t.columns[i].width = Inches(w)

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement('w:tblHeader'); el.set(qn('w:val'), 'true'); trPr.append(el)

def no_split(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement('w:cantSplit'); el.set(qn('w:val'), 'true'); trPr.append(el)

def add_runs(par, text, size=None, bold_all=False, color=None, italic=False):
    """Supports **bold** segments inside text."""
    parts = text.split('**')
    for i, part in enumerate(parts):
        if part == '':
            continue
        r = par.add_run(part)
        r.bold = bold_all or (i % 2 == 1)
        r.italic = italic
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = color
    return par

def cell_text(cell, text, size=8.5, bold=False, color=None, align=None):
    cell.text = ''
    lines = text if isinstance(text, list) else [text]
    first = True
    for line in lines:
        p = cell.paragraphs[0] if first else cell.add_paragraph()
        first = False
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        if align: p.alignment = align
        bullet = line.startswith('- ')
        if bullet:
            line = '\u2022 ' + line[2:]
            p.paragraph_format.left_indent = Inches(0.12)
            p.paragraph_format.first_line_indent = Inches(-0.12)
        add_runs(p, line, size=size, bold_all=bold, color=color)

def make_table(doc, headers, rows, widths, header_fill='1F3A5F', size=8.5, zebra=True):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    set_cell_margins(t)
    hdr = t.rows[0]
    repeat_header(hdr)
    fix_grid(t, widths)
    for i, h in enumerate(headers):
        c = hdr.cells[i]
        c.width = Inches(widths[i])
        cell_text(c, h, size=size, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
        shade(c, header_fill)
    for ri, r in enumerate(rows):
        row = t.add_row()
        for i, val in enumerate(r):
            c = row.cells[i]
            c.width = Inches(widths[i])
            cell_text(c, val, size=size)
            if zebra and ri % 2 == 1:
                shade(c, 'F2F5F9')
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def tier_table(doc, tier, rows, widths=(0.55, 0.85, 2.55, 2.2, 1.35)):
    """rows: list of [id, section, issue(list), revision(list), fallback(list)]"""
    t = doc.add_table(rows=1, cols=5)
    t.style = 'Table Grid'; t.autofit = False; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_cell_margins(t)
    hdr = t.rows[0]; repeat_header(hdr)
    fix_grid(t, widths)
    heads = ['ID', 'Draft \u00a7', 'Issue and evidence', 'Recommended revision', 'Fallback / notes']
    for i, h in enumerate(heads):
        c = hdr.cells[i]; c.width = Inches(widths[i])
        cell_text(c, h, size=8.5, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
        shade(c, TIER_FILL[tier])
    for r in rows:
        row = t.add_row()
        for i, val in enumerate(r):
            c = row.cells[i]; c.width = Inches(widths[i])
            cell_text(c, val, size=8, bold=(i == 0))
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def add_page_number_field(par):
    run = par.add_run()
    f1 = OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'), 'begin')
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = 'PAGE'
    f2 = OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'), 'end')
    run._r.append(f1); run._r.append(it); run._r.append(f2)
    run.font.size = Pt(8)
