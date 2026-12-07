import sys
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def add_borders(tbl):
    tblPr = tbl._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        el = OxmlElement(f'w:{edge}')
        el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'4'); el.set(qn('w:space'),'0'); el.set(qn('w:color'),'000000')
        borders.append(el)
    for old in tblPr.findall(qn('w:tblBorders')):
        tblPr.remove(old)
    tblPr.append(borders)

def add_field(run, instr):
    f1=OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'),'begin')
    it=OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text=instr
    f2=OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'),'separate')
    t=OxmlElement('w:t'); t.text='1'
    f3=OxmlElement('w:fldChar'); f3.set(qn('w:fldCharType'),'end')
    for el in (f1,it,f2,t,f3): run._r.append(el)

def main(src, dst, footer_text, center_cover_count=0):
    d=Document(src)
    for sec in d.sections:
        sec.left_margin=sec.right_margin=Inches(1)
        sec.top_margin=sec.bottom_margin=Inches(1)
        fp=sec.footer.paragraphs[0] if sec.footer.paragraphs else sec.footer.add_paragraph()
        fp.text=''
        fp.alignment=WD_ALIGN_PARAGRAPH.CENTER
        r=fp.add_run(footer_text+'  |  Page '); r.font.size=Pt(8); r.font.name='Times New Roman'
        r2=fp.add_run(); r2.font.size=Pt(8); add_field(r2,'PAGE')
    for t in d.tables:
        add_borders(t)
        for row in t.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for r in p.runs: r.font.size=Pt(9)
    for i,p in enumerate(d.paragraphs[:center_cover_count]):
        p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    # set body font size for table-free paragraphs in Compact style
    for p in d.paragraphs:
        if p.style.name in ('Body Text','First Paragraph','Normal'):
            p.paragraph_format.space_after=Pt(6)
            if p.style.name!='Normal' or True:
                p.alignment = p.alignment if p.alignment is not None else WD_ALIGN_PARAGRAPH.JUSTIFY
    d.save(dst)
    print('saved',dst)

if __name__=='__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv)>4 else 0)
