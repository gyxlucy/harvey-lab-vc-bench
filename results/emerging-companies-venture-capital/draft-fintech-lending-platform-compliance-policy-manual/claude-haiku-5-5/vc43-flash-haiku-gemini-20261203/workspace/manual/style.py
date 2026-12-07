from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

doc = Document('build/raw.docx')
NAVY = RGBColor(0x1F,0x3A,0x5F)

for s in doc.sections:
    s.left_margin = s.right_margin = Inches(0.85)
    s.top_margin = s.bottom_margin = Inches(0.8)

def set_font(style, name='Calibri', size=None, bold=None, color=None):
    style.font.name = name
    rpr = style.element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ['w:ascii','w:hAnsi','w:cs','w:eastAsia']:
        rf.set(qn(a), name)
    if size: style.font.size = Pt(size)
    if bold is not None: style.font.bold = bold
    if color is not None: style.font.color.rgb = color

st = doc.styles
for name in ['Normal','Body Text','First Paragraph','Compact']:
    if name in [x.name for x in st]:
        set_font(st[name], size=10)
        pf = st[name].paragraph_format
        pf.space_after = Pt(5); pf.space_before = Pt(0); pf.line_spacing = 1.08
for name,size in [('Title',24),('Subtitle',13),('Heading 1',16),('Heading 2',12.5),('Heading 3',11)]:
    if name in [x.name for x in st]:
        set_font(st[name], size=size, bold=True, color=NAVY)
        st[name].paragraph_format.space_before = Pt(10 if name!='Heading 1' else 4)
        st[name].paragraph_format.space_after = Pt(6)
        st[name].paragraph_format.keep_with_next = True

# Table formatting
def set_cell_borders(tbl):
    tblPr = tbl._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ['top','left','bottom','right','insideH','insideV']:
        el = OxmlElement(f'w:{edge}')
        el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'4'); el.set(qn('w:space'),'0'); el.set(qn('w:color'),'8C9BB0')
        borders.append(el)
    old = tblPr.find(qn('w:tblBorders'))
    if old is not None: tblPr.remove(old)
    tblPr.append(borders)

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),hexcolor)
    tcPr.append(shd)

for t in doc.tables:
    set_cell_borders(t)
    # full width
    tblPr = t._tbl.tblPr
    tblW = tblPr.find(qn('w:tblW'))
    if tblW is None:
        tblW = OxmlElement('w:tblW'); tblPr.append(tblW)
    tblW.set(qn('w:type'),'pct'); tblW.set(qn('w:w'),'5000')
    for ri,row in enumerate(t.rows):
        # repeat header row
        if ri==0:
            trPr = row._tr.get_or_add_trPr()
            th = OxmlElement('w:tblHeader'); th.set(qn('w:val'),'true'); trPr.append(th)
        for cell in row.cells:
            if ri==0: shade(cell,'DCE4EE')
            for p in cell.paragraphs:
                p.paragraph_format.space_after = Pt(1); p.paragraph_format.space_before = Pt(1)
                p.paragraph_format.line_spacing = 1.0
                for r in p.runs:
                    r.font.size = Pt(8.5)
                    if ri==0: r.font.bold = True

# Header/footer
sec = doc.sections[0]
hp = sec.header.paragraphs[0] if sec.header.paragraphs else sec.header.add_paragraph()
hp.text = 'Aureus Financial Technologies, Inc. — Compliance Policy Manual — v1.0 Board Review Draft — CONFIDENTIAL'
hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
for r in hp.runs: r.font.size = Pt(8); r.font.color.rgb = RGBColor(0x59,0x59,0x59)
fp = sec.footer.paragraphs[0] if sec.footer.paragraphs else sec.footer.add_paragraph()
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
def field(par, instr):
    r = par.add_run(); f1 = OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'),'begin'); r._r.append(f1)
    r2 = par.add_run(); it = OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text = instr; r2._r.append(it)
    r3 = par.add_run(); f2 = OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'),'end'); r3._r.append(f2)
    for x in (r,r2,r3): x.font.size = Pt(8)
r0 = fp.add_run('Draft — not effective until adopted by the Board. Subject to counsel review.   Page '); r0.font.size=Pt(8)
field(fp,'PAGE')
doc.core_properties.title = 'Aureus Financial Technologies, Inc. — Compliance Policy Manual (v1.0 Board Review Draft)'
doc.core_properties.author = 'Office of the Chief Compliance Officer'
doc.save('build/aureus-compliance-policy-manual.docx')
print('saved')
