import docx, copy
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

d = docx.Document('memo_raw.docx')

# Page setup
for s in d.sections:
    s.left_margin = s.right_margin = Inches(0.9)
    s.top_margin = s.bottom_margin = Inches(0.85)
    s.page_width = Inches(8.5); s.page_height = Inches(11)

# Base fonts
def set_font(style, size=None, bold=None, color=None, name='Calibri'):
    f = style.font
    f.name = name
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = OxmlElement('w:rFonts'); rpr.append(rfonts)
    for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'):
        rfonts.set(qn(a), name)
    if size: f.size = Pt(size)
    if bold is not None: f.bold = bold
    if color is not None: f.color.rgb = color

for nm in ['Normal','Body Text','First Paragraph','Compact']:
    if nm in [s.name for s in d.styles]:
        st = d.styles[nm]; set_font(st, 10.5)
        pf = st.paragraph_format; pf.space_after = Pt(5); pf.space_before = Pt(0); pf.line_spacing = 1.08
navy = RGBColor(0x1F,0x2A,0x44)
for nm,sz in [('Title',18),('Heading 1',13),('Heading 2',11.5),('Heading 3',10.5)]:
    if nm in [s.name for s in d.styles]:
        st = d.styles[nm]; set_font(st, sz, True, navy)
        st.paragraph_format.space_before = Pt(12 if nm!='Heading 2' else 9)
        st.paragraph_format.space_after = Pt(4)
        st.paragraph_format.keep_with_next = True

# Title centered
for p in d.paragraphs[:3]:
    if p.style.name == 'Title':
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Table helpers
def set_cell_shading(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),hexcolor)
    tcPr.append(shd)

def set_borders(tbl, color='8A94A6', sz='4'):
    tblPr = tbl._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        el = OxmlElement(f'w:{edge}')
        el.set(qn('w:val'),'single'); el.set(qn('w:sz'),sz); el.set(qn('w:space'),'0'); el.set(qn('w:color'),color)
        borders.append(el)
    old = tblPr.find(qn('w:tblBorders'))
    if old is not None: tblPr.remove(old)
    tblPr.append(borders)

def set_widths(tbl, widths_in):
    total = sum(widths_in)
    tblPr = tbl._tbl.tblPr
    tblW = tblPr.find(qn('w:tblW'))
    if tblW is None:
        tblW = OxmlElement('w:tblW'); tblPr.append(tblW)
    tblW.set(qn('w:w'), str(int(total*1440))); tblW.set(qn('w:type'),'dxa')
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'),'fixed'); tblPr.append(lay)
    grid = tbl._tbl.tblGrid
    gcs = grid.findall(qn('w:gridCol'))
    for gc,w in zip(gcs, widths_in):
        gc.set(qn('w:w'), str(int(w*1440)))
    for row in tbl.rows:
        for cell,w in zip(row.cells, widths_in):
            cell.width = Inches(w)

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement('w:tblHeader'); el.set(qn('w:val'),'true'); trPr.append(el)

usable = 8.5 - 1.8  # inches
def col_weights(tbl):
    ncol = len(tbl.columns)
    lens = [0.0]*ncol
    for row in tbl.rows:
        for i,c in enumerate(row.cells[:ncol]):
            lens[i] += min(len(c.text), 220)
    n = len(tbl.rows)
    avg = [max(4.0, l/max(n,1)) for l in lens]
    return avg

for ti, tbl in enumerate(d.tables):
    ncol = len(tbl.columns)
    is_header_block = (ti == 0)  # TO/FROM block
    set_borders(tbl, color='FFFFFF' if is_header_block else '8A94A6')
    if is_header_block:
        set_widths(tbl, [1.6, usable-1.6])
        for row in tbl.rows:
            for c in row.cells:
                for p in c.paragraphs:
                    for r in p.runs: r.font.size = Pt(10.5)
        continue
    w = col_weights(tbl)
    # sqrt-dampen so narrow ID columns don't vanish
    import math
    w2 = [math.sqrt(x) for x in w]
    tot = sum(w2)
    widths = [usable * x / tot for x in w2]
    # minimum width 0.45in
    widths = [max(0.45, x) for x in widths]
    scale = usable / sum(widths)
    widths = [x*scale for x in widths]
    set_widths(tbl, widths)
    # header row formatting
    hdr = tbl.rows[0]
    repeat_header(hdr)
    for c in hdr.cells:
        set_cell_shading(c, '1F2A44')
    for ri,row in enumerate(tbl.rows):
        for c in row.cells:
            for p in c.paragraphs:
                p.paragraph_format.space_after = Pt(1)
                p.paragraph_format.space_before = Pt(1)
                p.paragraph_format.line_spacing = 1.0
                for r in p.runs:
                    r.font.size = Pt(8.5)
                    if ri == 0:
                        r.font.bold = True
                        r.font.color.rgb = RGBColor(0xFF,0xFF,0xFF)
            if ri>0 and ri%2==0:
                set_cell_shading(c, 'F2F4F7')

# Footer: confidentiality + page number
for s in d.sections:
    ft = s.footer
    p = ft.paragraphs[0] if ft.paragraphs else ft.add_paragraph()
    p.text = ''
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('Privileged & Confidential — Attorney Work Product — Draft    |    Page ')
    r.font.size = Pt(8); r.font.color.rgb = RGBColor(0x55,0x5F,0x70)
    def fld(par, instr):
        run = par.add_run(); run.font.size = Pt(8)
        b = OxmlElement('w:fldChar'); b.set(qn('w:fldCharType'),'begin'); run._r.append(b)
        run2 = par.add_run(); run2.font.size = Pt(8)
        it = OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text = instr; run2._r.append(it)
        run3 = par.add_run(); run3.font.size = Pt(8)
        e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'),'end'); run3._r.append(e)
    fld(p, 'PAGE')
    h = s.header
    hp = h.paragraphs[0] if h.paragraphs else h.add_paragraph()
    hp.text = ''
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hr = hp.add_run('Luminos Biosciences — Series B IRA Issues Memorandum'); hr.font.size = Pt(8); hr.font.color.rgb = RGBColor(0x55,0x5F,0x70); hr.italic = True

# Remove empty first paragraph if pandoc created one for table header
d.core_properties.title = 'Luminos Biosciences — Series B IRA Issues Memorandum'
d.core_properties.author = 'Jordan Achebe'
import os
os.makedirs('/workspace/output', exist_ok=True) if False else None
d.save('ira-issue-memorandum.docx')
print('saved')
