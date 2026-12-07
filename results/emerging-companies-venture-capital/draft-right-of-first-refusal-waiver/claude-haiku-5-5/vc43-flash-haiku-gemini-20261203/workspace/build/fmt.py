import sys
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def borders(tbl):
    tblPr = tbl._tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        e = OxmlElement(f'w:{edge}')
        e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'4'); e.set(qn('w:space'),'0'); e.set(qn('w:color'),'808080')
        b.append(e)
    tblPr.append(b)

def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    s = OxmlElement('w:shd'); s.set(qn('w:val'),'clear'); s.set(qn('w:color'),'auto'); s.set(qn('w:fill'),color)
    tcPr.append(s)

def fmt(src, dst, base=10.5, tbl_size=8.5, plain_first_table=False):
    d = Document(src)
    for s in d.sections:
        s.left_margin = s.right_margin = Inches(1)
        s.top_margin = s.bottom_margin = Inches(0.9)
    for name in ['Normal','Body Text','First Paragraph','Compact']:
        try:
            st = d.styles[name]
            st.font.name = 'Calibri'; st.font.size = Pt(base)
            st.element.rPr.rFonts.set(qn('w:eastAsia'),'Calibri')
            st.paragraph_format.space_after = Pt(5)
        except KeyError:
            pass
    for name,size,color in [('Title',16,'1F3864'),('Heading 1',13,'1F3864'),('Heading 2',11.5,'1F3864')]:
        try:
            st = d.styles[name]; st.font.name='Calibri'; st.font.size=Pt(size); st.font.color.rgb=RGBColor.from_string(color); st.font.bold=True
            st.paragraph_format.space_before=Pt(10); st.paragraph_format.space_after=Pt(4)
        except KeyError: pass
    for i,t in enumerate(d.tables):
        if plain_first_table and i==0:
            for row in t.rows:
                for c in row.cells:
                    for p in c.paragraphs:
                        for r in p.runs: r.font.size=Pt(base)
            continue
        borders(t)
        for ri,row in enumerate(t.rows):
            for c in row.cells:
                if ri==0: shade(c,'D9E2F3')
                for p in c.paragraphs:
                    p.paragraph_format.space_after=Pt(1)
                    for r in p.runs:
                        r.font.size=Pt(tbl_size)
                        if ri==0: r.font.bold=True
    d.save(dst)

if __name__=='__main__':
    fmt(sys.argv[1], sys.argv[2], plain_first_table=(len(sys.argv)>3 and sys.argv[3]=='memo'))
