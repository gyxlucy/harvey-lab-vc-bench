import sys
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def set_borders(tbl):
    tblPr = tbl._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        el = OxmlElement(f'w:{edge}')
        el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'4'); el.set(qn('w:space'),'0'); el.set(qn('w:color'),'808080')
        borders.append(el)
    for old in tblPr.findall(qn('w:tblBorders')): tblPr.remove(old)
    tblPr.append(borders)

def add_field(run, instr):
    f1=OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'),'begin')
    it=OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text=instr
    f2=OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'),'separate')
    t=OxmlElement('w:t'); t.text='1'
    f3=OxmlElement('w:fldChar'); f3.set(qn('w:fldCharType'),'end')
    for el in (f1,it,f2,t,f3): run._r.append(el)

def process(src, dst, header_text, small_tables_font=8.5):
    d=Document(src)
    for s in d.sections:
        s.left_margin=s.right_margin=Inches(1); s.top_margin=s.bottom_margin=Inches(0.9)
        hp=s.header.paragraphs[0]; hp.text=header_text
        for r in hp.runs: r.font.size=Pt(8); r.font.italic=True; r.font.name='Times New Roman'
        fp=s.footer.paragraphs[0]; fp.alignment=1
        r=fp.add_run('Page '); r.font.size=Pt(9)
        r2=fp.add_run(); r2.font.size=Pt(9); add_field(r2,'PAGE')
    for tbl in d.tables:
        set_borders(tbl)
        ncols=len(tbl.columns)
        size = small_tables_font if ncols>=5 else 9.5
        for row in tbl.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for r in p.runs:
                        r.font.size=Pt(size); r.font.name='Times New Roman'
    for p in d.paragraphs:
        if 'NTD' in p.text:
            for r in p.runs:
                r.font.color.rgb=RGBColor(0x1F,0x3A,0x93)
        for r in p.runs:
            if r.font.name is None: r.font.name='Times New Roman'
    d.save(dst)
    print('saved',dst)

if __name__=='__main__':
    process(sys.argv[1],sys.argv[2],sys.argv[3])

WIDTHS = {
 'Standard Terms §': [1.0,2.0,2.7,0.8],
 'No.': [0.4,1.5,1.7,0.95,0.9,1.05],
 'Scenario': [2.0,0.9,0.9,1.0,0.9,0.8],
 'Event': [2.4,2.0,2.1],
 'Source': [1.6,1.6,1.7,1.6],
 'Item': [1.3,1.8,1.9,1.5],
 'Buyer item': [1.1,1.6,1.9,1.9],
 '#': [0.35,3.2,1.6,1.35],
 'Element': [1.4,5.1],
}
def apply_widths(path):
    d=Document(path)
    n=0
    for tbl in d.tables:
        first=tbl.rows[0].cells[0].text.strip()
        if first in WIDTHS and len(WIDTHS[first])==len(tbl.columns):
            w=WIDTHS[first]
            tbl.autofit=False
            tblPr=tbl._tbl.tblPr
            for el in tblPr.findall(qn('w:tblW')): tblPr.remove(el)
            tw=OxmlElement('w:tblW'); tw.set(qn('w:w'),str(int(sum(w)*1440))); tw.set(qn('w:type'),'dxa'); tblPr.append(tw)
            grid=tbl._tbl.tblGrid
            for gc,wi in zip(grid.findall(qn('w:gridCol')),w): gc.set(qn('w:w'),str(int(wi*1440)))
            for row in tbl.rows:
                for cell,wi in zip(row.cells,w): cell.width=Inches(wi)
            n+=1
    d.save(path); print('widths applied to',n,'tables in',path)
