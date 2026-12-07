import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import sys

src, dst = sys.argv[1], sys.argv[2]
d = docx.Document(src)

# page setup
for s in d.sections:
    s.left_margin = s.right_margin = Inches(0.75)
    s.top_margin = s.bottom_margin = Inches(0.7)

# base fonts
def set_font(style, size, bold=None, color=None):
    style.font.name = 'Calibri'
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = OxmlElement('w:rFonts'); rpr.append(rfonts)
    for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'):
        rfonts.set(qn(a),'Calibri')
    style.font.size = Pt(size)
    if bold is not None: style.font.bold = bold
    if color is not None: style.font.color.rgb = color

names = [s.name for s in d.styles]
for n in ['Normal','Body Text','First Paragraph','Compact']:
    if n in names: set_font(d.styles[n], 10)
for n,sz in [('Title',18),('Heading 1',13),('Heading 2',11),('Heading 3',10.5)]:
    if n in names: set_font(d.styles[n], sz, bold=True, color=RGBColor(0x1F,0x3A,0x5F))
for n in ['Body Text','First Paragraph']:
    if n in names:
        pf = d.styles[n].paragraph_format
        pf.space_after = Pt(5); pf.space_before = Pt(0)

# table helpers
def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),hexcolor)
    tcPr.append(shd)

def borders(tbl):
    tblPr = tbl._tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        e = OxmlElement(f'w:{edge}')
        e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'4'); e.set(qn('w:space'),'0'); e.set(qn('w:color'),'8C8C8C')
        b.append(e)
    tblPr.append(b)

def cell_margins(tbl):
    tblPr = tbl._tbl.tblPr
    m = OxmlElement('w:tblCellMar')
    for side,val in (('top',20),('bottom',20),('left',60),('right',60)):
        e = OxmlElement(f'w:{side}'); e.set(qn('w:w'),str(val)); e.set(qn('w:type'),'dxa'); m.append(e)
    tblPr.append(m)

def set_widths(tbl, widths_in):
    tbl.autofit = False
    tblPr = tbl._tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'),'fixed'); tblPr.append(lay)
    # grid
    grid = tbl._tbl.tblGrid
    gcs = grid.findall(qn('w:gridCol'))
    for gc,w in zip(gcs,widths_in):
        gc.set(qn('w:w'), str(int(w*1440)))
    for row in tbl.rows:
        for idx,cell in enumerate(row.cells):
            if idx < len(widths_in):
                cell.width = Inches(widths_in[idx])

TOTAL = 7.0
for ti,tbl in enumerate(d.tables):
    ncol = len(tbl.columns)
    # measure average length per column (cap to limit extremes)
    lens = [0.0]*ncol
    for row in tbl.rows:
        for i,c in enumerate(row.cells[:ncol]):
            L = min(len(c.text), 260)
            lens[i] += max(L, 4)
    weights = [max(l, 1) ** 0.85 for l in lens]
    tot = sum(weights)
    widths = [max(0.72, TOTAL * w / tot) for w in weights]
    scale = TOTAL / sum(widths)
    widths = [w*scale for w in widths]
    borders(tbl); cell_margins(tbl); set_widths(tbl, widths)
    fs = 7.5 if ncol >= 5 else 8.5
    if ncol >= 6: fs = 7.5
    for ri,row in enumerate(tbl.rows):
        for cell in row.cells:
            for p in cell.paragraphs:
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.space_before = Pt(0)
                for r in p.runs:
                    r.font.size = Pt(fs)
                    r.font.name = 'Calibri'
                    if ri == 0 and ti not in (0,1,2):
                        r.font.bold = True
            if ri == 0 and ti not in (0,1,2):
                shade(cell,'DCE3EC')
    # repeat header row
    if ti not in (0,1,2) and len(tbl.rows) > 0:
        trPr = tbl.rows[0]._tr.get_or_add_trPr()
        h = OxmlElement('w:tblHeader'); h.set(qn('w:val'),'true'); trPr.append(h)

# footer with confidentiality and page number
for s in d.sections:
    f = s.footer
    p = f.paragraphs[0] if f.paragraphs else f.add_paragraph()
    p.text = ''
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('Privileged & Confidential — Attorney Work Product — Page ')
    r.font.size = Pt(8); r.font.name='Calibri'
    # PAGE field
    run = p.add_run(); run.font.size = Pt(8)
    f1 = OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'),'begin')
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text = 'PAGE'
    f2 = OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'),'end')
    run._r.append(f1); run._r.append(it); run._r.append(f2)

d.save(dst)
print('saved', dst, 'tables', len(d.tables))
