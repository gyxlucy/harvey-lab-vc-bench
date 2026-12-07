from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

doc = Document('memo_raw.docx')

# page setup
for sec in doc.sections:
    sec.left_margin = sec.right_margin = Inches(0.9)
    sec.top_margin = sec.bottom_margin = Inches(0.85)

# base styles
def set_font(style, name='Calibri', size=None, bold=None, color=None):
    style.font.name = name
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = OxmlElement('w:rFonts'); rpr.append(rfonts)
    for a in ['w:ascii','w:hAnsi','w:cs','w:eastAsia']:
        rfonts.set(qn(a), name)
    if size: style.font.size = Pt(size)
    if bold is not None: style.font.bold = bold
    if color is not None: style.font.color.rgb = RGBColor(*color)

st = doc.styles
for name in ['Normal','Body Text','First Paragraph','Compact']:
    if name in [s.name for s in st]:
        set_font(st[name], size=10)
        pf = st[name].paragraph_format
        pf.space_after = Pt(5); pf.space_before = Pt(0); pf.line_spacing = 1.08
navy=(0x1F,0x3A,0x5F)
for name,size in [('Heading 1',13),('Heading 2',11),('Heading 3',10)]:
    if name in [s.name for s in st]:
        set_font(st[name], size=size, bold=True, color=navy)
        st[name].paragraph_format.space_before = Pt(12 if name=='Heading 1' else 8)
        st[name].paragraph_format.space_after = Pt(4)
        st[name].paragraph_format.keep_with_next = True
# Title (pandoc 'Title' not used); convert the MEMORANDUM heading to centered
for p in doc.paragraphs:
    if p.style.name == 'Heading 1' and p.text.strip()=='MEMORANDUM':
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs: r.font.size = Pt(16)
    if p.text.startswith('PRIVILEGED AND CONFIDENTIAL'):
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs: r.font.size = Pt(9); r.font.color.rgb = RGBColor(0x9C,0x1C,0x1C)

def set_cell_shading(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),hex_color)
    tcPr.append(shd)

def set_borders(tbl, sz=4, color='8A9BB0', none=False):
    tblPr = tbl._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ['top','left','bottom','right','insideH','insideV']:
        el = OxmlElement(f'w:{edge}')
        if none:
            el.set(qn('w:val'),'nil')
        else:
            el.set(qn('w:val'),'single'); el.set(qn('w:sz'),str(sz)); el.set(qn('w:space'),'0'); el.set(qn('w:color'),color)
        borders.append(el)
    old = tblPr.find(qn('w:tblBorders'))
    if old is not None: tblPr.remove(old)
    tblPr.append(borders)

def set_cell_margins(tbl, top=40, bottom=40, left=70, right=70):
    tblPr = tbl._tbl.tblPr
    mar = OxmlElement('w:tblCellMar')
    for k,v in [('top',top),('left',left),('bottom',bottom),('right',right)]:
        el = OxmlElement(f'w:{k}'); el.set(qn('w:w'),str(v)); el.set(qn('w:type'),'dxa'); mar.append(el)
    tblPr.append(mar)

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement('w:tblHeader'); el.set(qn('w:val'),'true'); trPr.append(el)


def set_col_widths(t, total_in=6.7, weights=None):
    ncols=len(t.columns)
    if weights is None:
        import statistics
        weights=[]
        for j in range(ncols):
            lens=[]
            for row in t.rows:
                txt=row.cells[j].text.strip()
                if txt: lens.append(len(txt))
            avg = statistics.mean(lens) if lens else 6
            mx = max(lens) if lens else 6
            w = min(max(avg,4),45) + 0.15*min(mx,80)/1.0*0.1
            weights.append(max(w,4))
    # minimum width so the longest word in each column never breaks mid-word
    mins=[]
    for j in range(ncols):
        words=[]
        for row in t.rows:
            words+= row.cells[j].text.split()
        mw=max([len(x) for x in words] or [4])
        mins.append(mw*0.078+0.14)
    fixed=[None]*ncols
    for _ in range(5):
        free=[j for j in range(ncols) if fixed[j] is None]
        rem=total_in-sum(f for f in fixed if f is not None)
        tot=sum(weights[j] for j in free) or 1
        changed=False
        for j in free:
            w=rem*weights[j]/tot
            if w<mins[j]:
                fixed[j]=mins[j]; changed=True
        if not changed: break
    widths=[]
    free=[j for j in range(ncols) if fixed[j] is None]
    rem=total_in-sum(f for f in fixed if f is not None)
    tot=sum(weights[j] for j in free) or 1
    for j in range(ncols):
        widths.append(fixed[j] if fixed[j] is not None else rem*weights[j]/tot)
    tblPr=t._tbl.tblPr
    # fixed layout
    lay=tblPr.find(qn('w:tblLayout'))
    if lay is None:
        lay=OxmlElement('w:tblLayout'); tblPr.append(lay)
    lay.set(qn('w:type'),'fixed')
    tblW=tblPr.find(qn('w:tblW'))
    if tblW is None:
        tblW=OxmlElement('w:tblW'); tblPr.append(tblW)
    tblW.set(qn('w:type'),'dxa'); tblW.set(qn('w:w'),str(int(total_in*1440)))
    grid=t._tbl.tblGrid
    cols=grid.findall(qn('w:gridCol'))
    for gc,w in zip(cols,widths):
        gc.set(qn('w:w'),str(int(w*1440)))
    for row in t.rows:
        for c,w in zip(row.cells,widths):
            c.width=Inches(w)
    return widths

tables = doc.tables
print("tables:", len(tables))
for i,t in enumerate(tables):
    # title block (first table): no borders, delete empty header row
    first_row_text = ''.join(c.text for c in t.rows[0].cells).strip()
    if i == 0:
        set_borders(t, none=True)
        if first_row_text == '':
            t._tbl.remove(t.rows[0]._tr)
        for row in t.rows:
            for c in row.cells:
                for p in c.paragraphs:
                    p.paragraph_format.space_after = Pt(2)
                    for r in p.runs: r.font.size = Pt(10)
        # set column widths
        set_col_widths(t, weights=[1.0,5.0])
        continue
    set_borders(t)
    set_cell_margins(t)
    # font size and header shading
    ncols = len(t.columns)
    small = 8 if ncols>=5 else 9
    if ncols>=8: small=7.5
    for ri,row in enumerate(t.rows):
        for c in row.cells:
            for p in c.paragraphs:
                p.paragraph_format.space_after = Pt(1)
                p.paragraph_format.space_before = Pt(1)
                p.paragraph_format.line_spacing = 1.0
                for r in p.runs:
                    r.font.size = Pt(small)
            if ri == 0:
                set_cell_shading(c, '1F3A5F')
                for p in c.paragraphs:
                    for r in p.runs:
                        r.font.bold = True; r.font.color.rgb = RGBColor(0xFF,0xFF,0xFF)
            elif ri % 2 == 0:
                set_cell_shading(c, 'F2F5F9')
    repeat_header(t.rows[0])
    set_col_widths(t)

# header/footer
sec = doc.sections[0]
hp = sec.header.paragraphs[0] if sec.header.paragraphs else sec.header.add_paragraph()
hp.text = 'Cascade Robotics, Inc. | Series C Cap Table Analysis | Privileged and Confidential, Draft'
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
for r in hp.runs: r.font.size = Pt(8); r.font.color.rgb = RGBColor(0x6B,0x7A,0x8F)
fp = sec.footer.paragraphs[0] if sec.footer.paragraphs else sec.footer.add_paragraph()
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
def add_field(par, instr):
    r = par.add_run()
    f1 = OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'),'begin')
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text = instr
    f2 = OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'),'separate')
    t = OxmlElement('w:t'); t.text = '1'
    f3 = OxmlElement('w:fldChar'); f3.set(qn('w:fldCharType'),'end')
    for el in [f1,it,f2,t,f3]: r._r.append(el)
    r.font.size = Pt(8)
rr = fp.add_run('Page '); rr.font.size = Pt(8)
add_field(fp, 'PAGE')

doc.core_properties.title = 'Cap Table Analysis Memo: Cascade Robotics Series C'
doc.core_properties.author = 'Deal Team'
doc.save('/tmp/memo_styled.docx')
import shutil; shutil.copy('/tmp/memo_styled.docx', '../output/cap-table-analysis-memo.docx') if False else None
print('saved')
